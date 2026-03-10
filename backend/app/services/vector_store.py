import chromadb
from chromadb.api.models.Collection import Collection
from chromadb.config import Settings as ChromaSettings

from app.config import settings


class VectorStore:
    def __init__(self) -> None:
        settings.chroma_abs_dir.mkdir(parents=True, exist_ok=True)
        chroma_settings = ChromaSettings(anonymized_telemetry=settings.chroma_anonymized_telemetry)
        self.client = chromadb.PersistentClient(
            path=str(settings.chroma_abs_dir),
            settings=chroma_settings,
        )
        self.collection: Collection = self.client.get_or_create_collection(
            name=settings.chroma_collection_name,
            metadata={"hnsw:space": "cosine"},
        )

    def count(self) -> int:
        return self.collection.count()

    def upsert(
        self,
        ids: list[str],
        documents: list[str],
        metadatas: list[dict],
        embeddings: list[list[float]],
    ) -> None:
        self.collection.upsert(
            ids=ids,
            documents=documents,
            metadatas=metadatas,
            embeddings=embeddings,
        )

    def query(self, embedding: list[float], n_results: int) -> dict:
        return self.collection.query(
            query_embeddings=[embedding],
            n_results=n_results,
            include=["distances", "metadatas", "documents"],
        )
