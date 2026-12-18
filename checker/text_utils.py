"""Small, deterministic text processing helpers."""
import re

STOP_WORDS = set("a an the is are be been being of to and or in on for by with can will may customers customer it its after within from that this".split())
NEGATIONS = {"not", "never", "no", "cannot", "can't", "won't", "without"}


def sentences(text: str) -> list[str]:
    """Split ordinary prose at sentence boundaries and line breaks."""
    return [s.strip() for s in re.split(r"(?<=[.!?])\s+|\n+", text.strip()) if s.strip()]


def claims(text: str) -> list[str]:
    """Separate sentences and explicit coordinated clauses."""
    return [part.strip(" ,") for sentence in sentences(text)
            for part in re.split(r",\s*(?:and|but)\s+|\s+(?:and|but)\s+(?=(?:the company|we|they|customers|refunds|shipping)\b)", sentence, flags=re.I)
            if part.strip(" ,")]


def tokens(text: str) -> set[str]:
    """Normalize words with a few common inflections."""
    words = re.findall(r"[a-z]+(?:'[a-z]+)?|\d+", text.lower().replace("’", "'"))
    aliases = {"returns": "return", "returned": "return", "refunds": "refund",
               "products": "product", "days": "day", "processed": "process",
               "received": "receive", "available": "available"}
    return {aliases.get(w, w) for w in words if w not in STOP_WORDS}


def negative(words: set[str]) -> bool:
    return bool(words & NEGATIONS)
