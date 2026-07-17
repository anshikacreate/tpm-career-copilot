from io import BytesIO
from pathlib import Path

from docx import Document
from pypdf import PdfReader

from app.utils.text_utils import normalize_whitespace


class UnsupportedFileTypeError(Exception):
    pass


def extract_text_from_pdf(file_bytes: bytes) -> str:
    reader = PdfReader(BytesIO(file_bytes))
    page_text = [page.extract_text() or "" for page in reader.pages]
    return "\n".join(page_text)


def extract_text_from_docx(file_bytes: bytes) -> str:
    document = Document(BytesIO(file_bytes))
    paragraphs = [paragraph.text for paragraph in document.paragraphs]
    return "\n".join(paragraphs)


def parse_resume_file(filename: str, file_bytes: bytes) -> str:
    suffix = Path(filename).suffix.lower()
    if suffix == ".pdf":
        text = extract_text_from_pdf(file_bytes)
    elif suffix == ".docx":
        text = extract_text_from_docx(file_bytes)
    else:
        raise UnsupportedFileTypeError("Only .pdf and .docx resume files are supported.")

    return normalize_whitespace(text)
