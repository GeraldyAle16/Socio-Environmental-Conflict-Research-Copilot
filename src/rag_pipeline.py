from src.chunking.chunker import TokenChunker
from src.embedding.embedder import OpenAIEmbedder
from src.vectorstore.chroma_store import ChromaVectorStore
from src.retrieval.retriever import Retriever
from src.generation.generator import Generator


class RAGPipeline:
    def __init__(
        self,
        collection_name: str = "research_copilot",
        chunk_size: int = 512,
        chunk_overlap: int = 50,
        n_results: int = 5,
        strategy: str = "v1"
    ):
        self.embedder = OpenAIEmbedder()
        self.vector_store = ChromaVectorStore()
        self.vector_store.create_collection(collection_name)
        self.retriever = Retriever(self.vector_store, self.embedder)
        self.generator = Generator()
        self.chunker = TokenChunker(chunk_size=chunk_size, chunk_overlap=chunk_overlap)
        self.n_results = n_results
        self.strategy = strategy

    def ingest_document(self, text: str, metadata: dict, doc_id: str):
        """
        Ingest a single document into the vector store.
        """
        chunks = self.chunker.chunk_text(text, metadata=metadata)

        ids = [f"{doc_id}_chunk_{i}" for i in range(len(chunks))]
        texts = [chunk["text"] for chunk in chunks]
        metadatas = [chunk["metadata"] for chunk in chunks]
        embeddings = self.embedder.embed_batch(texts)

        self.vector_store.add_documents(
            ids=ids,
            documents=texts,
            embeddings=embeddings,
            metadatas=metadatas
        )

        return len(chunks)

    def query(
        self,
        question: str,
        strategy: str = None,
        filter_papers: list = None
    ) -> tuple[str, list[dict]]:
        """
        Full RAG query: retrieve + generate.

        Returns:
            (answer, chunks) tuple
        """
        # Build filter if papers selected
        where = None
        if filter_papers:
            where = {"paper_id": {"$in": filter_papers}}

        # Retrieve relevant chunks
        chunks = self.retriever.retrieve(
            query=question,
            n_results=self.n_results,
            where=where
        )

        # Generate answer
        result = self.generator.generate(
            question=question,
            chunks=chunks,
            strategy=strategy or self.strategy
        )

        return result["answer"], chunks