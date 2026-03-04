import chromadb
from chromadb.config import Settings


class ChromaVectorStore:
    def __init__(self, persist_directory: str = "./chroma_db"):
        self.client = chromadb.PersistentClient(
            path=persist_directory,
            settings=Settings(anonymized_telemetry=False)
        )
        self.collection = None

    def create_collection(self, name: str):
        """Create or get a collection."""
        self.collection = self.client.get_or_create_collection(
            name=name,
            metadata={"hnsw:space": "cosine"}
        )

    def add_documents(
        self,
        ids: list[str],
        documents: list[str],
        embeddings: list[list[float]],
        metadatas: list[dict]
    ):
        """Add documents with embeddings and metadata."""
        # ChromaDB rechaza metadatos vacíos {} — garantizar al menos un campo
        safe_metadatas = [
            m if m else {"source": "unknown"}
            for m in metadatas
        ]
        self.collection.add(
            ids=ids,
            documents=documents,
            embeddings=embeddings,
            metadatas=safe_metadatas
        )

    def query(
        self,
        query_embedding: list[float],
        n_results: int = 5,
        where: dict = None
    ) -> dict:
        """Query similar documents."""
        return self.collection.query(
            query_embeddings=[query_embedding],
            n_results=n_results,
            where=where,
            include=["documents", "metadatas", "distances"]
        )