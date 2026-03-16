import pytest
from src.chunking.chunker import TokenChunker

def test_token_chunker_initialization():
    chunker = TokenChunker(chunk_size=512, chunk_overlap=50)
    assert chunker.chunk_size == 512
    assert chunker.chunk_overlap == 50

def test_chunk_text_basic():
    chunker = TokenChunker(chunk_size=10, chunk_overlap=2)
    text = "This is a test string to verify that chunking works as expected."
    chunks = chunker.chunk_text(text)
    
    assert len(chunks) > 0
    assert "text" in chunks[0]
    assert chunks[0]["token_count"] <= 10
