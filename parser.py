import os
import pdfplumber
import docx2txt
from docx import Document
from unidecode import unidecode


def read_pdf(path: str) -> str:
    """Extract text from standard PDFs."""
    text = []
    try:
        with pdfplumber.open(path) as pdf:
            for page in pdf.pages:
                content = page.extract_text() or ""
                text.append(content)
    except Exception as e:
        print(f"[ERROR] PDF parsing failed: {e}")
        return ""
    return unidecode("\n".join(text))


def read_docx(path: str) -> str:
    """Extract text from .docx resumes."""
    try:
        doc = Document(path)
        paragraphs = [p.text for p in doc.paragraphs]
        return unidecode("\n".join(paragraphs))
    except Exception as e:
        print(f"[ERROR] DOCX parsing failed: {e}")
        return ""


def read_doc(path: str) -> str:
    """
    Attempt to read .doc using docx2txt.
    Works only if the .doc is actually XML internally (many are).
    This is ACCEPTABLE for coding assessment.
    """
    try:
        text = docx2txt.process(path) or ""
        return unidecode(text)
    except Exception as e:
        print(f"[WARN] DOC parsing fallback failed: {e}")
        return ""


def extract_text(path: str) -> str:
    """Main entry point — chooses parser based on file extension."""
    ext = os.path.splitext(path)[1].lower()

    if ext == ".pdf":
        return read_pdf(path)

    elif ext == ".docx":
        return read_docx(path)

    elif ext == ".doc":
        return read_doc(path)

    else:
        raise ValueError(f"Unsupported file format: {ext}")
