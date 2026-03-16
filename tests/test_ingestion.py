import pytest
from src.ingestion.text_cleaner import clean_extracted_text

def test_clean_extracted_text_whitespace():
    raw_text = "This   has   too many    spaces."
    cleaned = clean_extracted_text(raw_text)
    assert cleaned == "This has too many spaces."

def test_clean_extracted_text_hyphens():
    raw_text = "The socio-\nenvironmental conflict"
    cleaned = clean_extracted_text(raw_text)
    assert "socio-environmental" in cleaned or "socioenvironmental" in cleaned
