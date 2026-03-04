import json
from pathlib import Path
from tqdm import tqdm

from src.ingestion.pdf_extractor import extract_text_from_pdf
from src.ingestion.text_cleaner import clean_extracted_text
from src.rag_pipeline import RAGPipeline


def load_catalog(catalog_path: str = "papers/paper_catalog.json") -> list[dict]:
    """Load paper metadata from catalog."""
    with open(catalog_path, "r", encoding="utf-8") as f:
        data = json.load(f)
    return data["papers"]


def ingest_all_papers():
    """Ingest all papers from the catalog into ChromaDB."""

    print("🚀 Starting ingestion pipeline...")

    pipeline = RAGPipeline(
        collection_name="research_copilot",
        chunk_size=512,
        chunk_overlap=50
    )

    papers = load_catalog()
    print(f"📚 Found {len(papers)} papers in catalog\n")

    total_chunks = 0

    for paper in tqdm(papers, desc="Ingesting papers"):
        paper_id = paper["id"]
        filename = paper["pdf_filename"]  # ← usa pdf_filename
        pdf_path = f"papers/{filename}"

        if not Path(pdf_path).exists():
            print(f"⚠️  File not found: {pdf_path} — skipping")
            continue

        try:
            extracted = extract_text_from_pdf(pdf_path)
            text = clean_extracted_text(extracted["text"])

            metadata = {
                "paper_id": paper_id,
                "paper_title": paper["title"],
                "authors": ", ".join(paper["authors"]),
                "year": str(paper["year"]),
                "venue": paper.get("journal", "unknown"),
                "filename": filename
            }

            n_chunks = pipeline.ingest_document(
                text=text,
                metadata=metadata,
                doc_id=paper_id
            )

            total_chunks += n_chunks
            print(f"✅ {paper['title'][:55]} → {n_chunks} chunks")

        except Exception as e:
            print(f"❌ Error ingesting {filename}: {e}")

    print(f"\n✅ Ingestion complete!")
    print(f"📊 Total chunks stored: {total_chunks}")


if __name__ == "__main__":
    ingest_all_papers()
    