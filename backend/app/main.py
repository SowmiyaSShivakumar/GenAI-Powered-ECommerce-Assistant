from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from app.config import settings
from app.schemas import SearchRequest, SearchResponse
from app.services.data_loader import load_dataset_rows
from app.services.ingestion_service import ingest_rows
from app.services.openai_service import OpenAIService
from app.services.search_service import search_products
from app.services.vector_store import VectorStore


@asynccontextmanager
async def lifespan(app: FastAPI):
    vector_store = VectorStore()
    openai_service = OpenAIService()
    rows = load_dataset_rows(settings.dataset_abs_path)
    rows_by_id = {str(row.get("product_id")): row for row in rows}
    app.state.vector_store = vector_store
    app.state.openai_service = openai_service
    app.state.rows_by_id = rows_by_id

    if vector_store.count() == 0:
        try:
            ingest_rows(rows=rows, vector_store=vector_store, openai_service=openai_service, batch_size=10)
        except Exception as exc:
            # Keep API up even if initial indexing fails; search returns empty until reindex succeeds.
            print(f"Initial indexing failed: {exc}")
    yield


app = FastAPI(
    title="GenAI E-Commerce Product Search API",
    version="0.1.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
def health() -> dict:
    return {"status": "ok"}


@app.post("/api/v1/search/products", response_model=SearchResponse)
def search_products_route(payload: SearchRequest) -> SearchResponse:
    vector_store: VectorStore = app.state.vector_store
    openai_service: OpenAIService = app.state.openai_service
    rows_by_id: dict = app.state.rows_by_id
    try:
        return search_products(
            query=payload.query,
            limit=payload.limit,
            rows_by_id=rows_by_id,
            vector_store=vector_store,
            openai_service=openai_service,
        )
    except Exception as exc:
        raise HTTPException(status_code=500, detail=f"Search failed: {exc}") from exc
