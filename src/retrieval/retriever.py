from src.embedding.embedder import OpenAIEmbedder
from src.vectorstore.chroma_store import ChromaVectorStore

class Retriever:
    def __init__(self, vector_store: ChromaVectorStore, embedder: OpenAIEmbedder):
        self.vector_store = vector_store
        self.embedder = embedder

    def retrieve(self, query: str, n_results: int = 5, where: dict = None) -> list[dict]:
        """
        Retrieve relevant chunks for a query.

        Returns:
            List of chunks with text, metadata, and similarity score.
        """
        # 1. Embed the query
        query_embedding = self.embedder.embed_text(query)

        # 2. Search in ChromaDB
        results = self.vector_store.query(
            query_embedding=query_embedding,
            n_results=n_results,
            where=where
        )

        # 3. Format results into structured chunks
        chunks = []
        documents = results["documents"][0]
        metadatas = results["metadatas"][0]
        distances = results["distances"][0]

        for doc, meta, dist in zip(documents, metadatas, distances):
            chunks.append({
                "chunk_id": meta.get("chunk_id", "unknown"),
                "text": doc,
                "metadata": {
                    "paper_id": meta.get("paper_id", "unknown"),
                    "paper_title": meta.get("paper_title", "unknown"),
                    "authors": meta.get("authors", "unknown"),
                    "year": meta.get("year", "unknown"),
                    "page_number": meta.get("page_number", "unknown"),
                    "section": meta.get("section", "unknown"),
                },
                "similarity_score": round(1 - dist, 4)  # distancia coseno → similitud
            })

        return chunks