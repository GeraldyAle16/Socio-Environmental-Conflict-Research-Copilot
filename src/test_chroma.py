from src.chunking.chunker import TokenChunker
from src.embedding.embedder import OpenAIEmbedder
from src.vectorstore.chroma_store import ChromaVectorStore
from src.retrieval.retriever import Retriever
from src.generation.generator import Generator


def main():
    # 1️⃣ Texto de prueba
    text = """
    Socio-environmental conflicts in Peru are often related to mining activities.
    Local communities demand environmental protection and fair distribution of benefits.
    The state plays a crucial mediation role.
    """

    # 2️⃣ Chunking
    chunker = TokenChunker(chunk_size=100, chunk_overlap=10)
    chunks = chunker.chunk_text(text, metadata={"source": "test", "paper_id": "test_001"})
    print(f"Generated {len(chunks)} chunks")

    # 3️⃣ Embeddings
    embedder = OpenAIEmbedder()
    texts = [chunk["text"] for chunk in chunks]
    embeddings = embedder.embed_batch(texts)
    print("Embeddings generated")

    # 4️⃣ Chroma Store
    store = ChromaVectorStore()
    store.create_collection("test_collection")

    ids = [f"chunk_{i}" for i in range(len(chunks))]
    metadatas = [chunk["metadata"] for chunk in chunks]

    store.add_documents(
        ids=ids,
        documents=texts,
        embeddings=embeddings,
        metadatas=metadatas
    )
    print("Documents stored in Chroma")

    # 5️⃣ Query test directo
    query = "What causes conflicts in Peru?"
    query_embedding = embedder.embed_text(query)
    results = store.query(query_embedding, n_results=2)

    print("\nQuery Results (raw):")
    for doc, meta, dist in zip(
        results["documents"][0],
        results["metadatas"][0],
        results["distances"][0],
    ):
        print("-" * 40)
        print("Distance:", dist)
        print("Text:", doc)

    # 6️⃣ Retriever test
    retriever = Retriever(vector_store=store, embedder=embedder)
    retrieved_chunks = retriever.retrieve(query, n_results=2)

    print("\nRetriever Results (structured):")
    for chunk in retrieved_chunks:
        print("-" * 40)
        print(f"Score:    {chunk['similarity_score']}")
        print(f"Paper:    {chunk['metadata']['paper_id']}")
        print(f"Text:     {chunk['text'][:80]}")

    # 7️⃣ Generation test
    generator = Generator()
    result = generator.generate(
        question=query,
        chunks=retrieved_chunks,
        strategy="v1"
    )

    print("\nGeneration Result (GPT-4):")
    print("-" * 40)
    print(result["answer"])


if __name__ == "__main__":
    main()