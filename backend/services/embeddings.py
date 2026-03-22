"""Embedding helpers backed by Gemini; JSON storage + cosine similarity."""
import json
from typing import List

from services.gemini_client import embed_text as gemini_embed_text
from services.gemini_client import embed_texts as gemini_embed_texts

# Re-export async embed functions used by agents and seed
embed_text = gemini_embed_text
embed_texts = gemini_embed_texts


def embedding_to_json(embedding: List[float]) -> str:
    """Store embedding as JSON string for DB."""
    return json.dumps(embedding)


def json_to_embedding(s: str | None) -> List[float]:
    """Load embedding from JSON string."""
    if not s:
        return []
    return json.loads(s)


def cosine_similarity(a: List[float], b: List[float]) -> float:
    """Cosine similarity between two vectors."""
    if not a or not b or len(a) != len(b):
        return 0.0
    dot = sum(x * y for x, y in zip(a, b))
    norm_a = sum(x * x for x in a) ** 0.5
    norm_b = sum(x * x for x in b) ** 0.5
    if norm_a == 0 or norm_b == 0:
        return 0.0
    return dot / (norm_a * norm_b)
