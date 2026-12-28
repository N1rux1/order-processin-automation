from processing.pdf_reader import extract_text
import pytest

def test_contains_text():
    text = extract_text("tests/fixtures/sample_order.pdf")
    assert "compras@criaderosanfrancisco.example" in text

def test_file_not_found():
    with pytest.raises(FileNotFoundError):
        extract_text("notExists.pdf")

    
