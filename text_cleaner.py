"""Module 2 (part 2): clean and normalize resume text."""
import re

EMAIL = re.compile(r"\S+@\S+\.\S+")
PHONE = re.compile(r"(\+?\d[\d\s\-()]{8,}\d)")
URL = re.compile(r"https?://\S+|www\.\S+")


def clean_text(text: str) -> str:
    """Lowercase, drop personal contact info, keep tech symbols (c++, c#, .net)."""
    text = text.lower()
    text = EMAIL.sub(" ", text)   # privacy / fairness: ignore contact details
    text = URL.sub(" ", text)
    text = PHONE.sub(" ", text)
    # keep letters, digits and symbols needed for skills: + # . / -
    text = re.sub(r"[^a-z0-9+#./\-\s]", " ", text)
    text = re.sub(r"\s+", " ", text)
    return text.strip()
