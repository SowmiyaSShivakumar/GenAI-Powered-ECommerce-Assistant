from app.config import settings
from app.services.data_loader import load_dataset_rows
from app.services.ingestion_service import ingest_rows
from app.services.openai_service import OpenAIService
from app.services.vector_store import VectorStore


def main() -> None:
    vector_store = VectorStore()
    openai_service = OpenAIService()
    rows = load_dataset_rows(settings.dataset_abs_path)
    ingested = ingest_rows(rows=rows, vector_store=vector_store, openai_service=openai_service)
    print(f"Ingested rows: {ingested}")
    print(f"Collection count: {vector_store.count()}")


if __name__ == "__main__":
    main()
