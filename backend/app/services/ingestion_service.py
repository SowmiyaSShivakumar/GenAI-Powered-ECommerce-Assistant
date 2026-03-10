from app.schemas import DatasetRow
from app.services.helpers import clean_text, compact_text, safe_float, safe_str
from app.services.openai_service import OpenAIService
from app.services.vector_store import VectorStore


def to_document_text(row: DatasetRow) -> str:
    text = compact_text(
        safe_str(row.get("product_name")),
        safe_str(row.get("description")),
        safe_str(row.get("specifications")),
        safe_str(row.get("ingredients")),
        safe_str(row.get("customer_reviews")),
        safe_str(row.get("category_name")),
        safe_str(row.get("root_category_name")),
    )
    return clean_text(text, max_chars=8000)


def to_metadata(row: DatasetRow) -> dict:
    # Keep metadata small and scalar-only for Chroma stability.
    return {
        "product_id": safe_str(row.get("product_id")),
        "product_name": safe_str(row.get("product_name")),
        "final_price": safe_float(row.get("final_price")),
        "rating": safe_float(row.get("rating")),
        "category_name": safe_str(row.get("category_name")),
        "root_category_name": safe_str(row.get("root_category_name")),
    }


def ingest_rows(
    rows: list[DatasetRow],
    vector_store: VectorStore,
    openai_service: OpenAIService,
    batch_size: int = 100,
) -> int:
    inserted_count = 0
    for start in range(0, len(rows), batch_size):
        batch = rows[start : start + batch_size]
        ids = []
        documents = []
        metadatas = []

        for index, row in enumerate(batch, start=start):
            product_id = safe_str(row.get("product_id")) or f"row-{index}"
            ids.append(product_id)
            documents.append(to_document_text(row))
            metadatas.append(to_metadata(row))

        embeddings = openai_service.embed_texts(documents)
        vector_store.upsert(ids=ids, documents=documents, metadatas=metadatas, embeddings=embeddings)
        inserted_count += len(batch)
    return inserted_count
