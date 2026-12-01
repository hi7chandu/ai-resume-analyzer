"""Module 1 + 2 (part 1): validate upload and extract text from PDF/DOCX."""
from io import BytesIO
from pypdf import PdfReader
from docx import Document

MAX_MB = 5
ALLOWED = (".pdf", ".docx")


def validate_file(filename: str, size_bytes: int):
    """Return (ok, message)."""
    if not filename.lower().endswith(ALLOWED):
        return False, "Only PDF and DOCX files are supported."
    if size_bytes > MAX_MB * 1024 * 1024:
        return False, f"File is larger than {MAX_MB} MB."
    return True, "OK"


def extract_text(file_bytes: bytes, filename: str) -> str:
    """Extract text from every PDF page or DOCX paragraph (+ tables). Nothing is saved to disk."""
    name = filename.lower()
    if name.endswith(".pdf"):
        reader = PdfReader(BytesIO(file_bytes))
        return "\n".join((page.extract_text() or "") for page in reader.pages)
    if name.endswith(".docx"):
        doc = Document(BytesIO(file_bytes))
        parts = [p.text for p in doc.paragraphs]
        for table in doc.tables:
            for row in table.rows:
                parts.extend(cell.text for cell in row.cells)
        return "\n".join(parts)
    raise ValueError("Unsupported file type")
