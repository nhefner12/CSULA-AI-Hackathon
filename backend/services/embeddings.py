"""OpenAI-compatible embedding service for semantic search."""
import json
from typing import List

from openai import AsyncOpenAI
from config import settings


client = AsyncOpenAI(api_key=settings.openai_api_key)


async def embed_text(text: str) -> List[float]:
    """Generate embedding for a single text. Returns list of floats."""
    if not text or not text.strip():
        return []
    response = await client.embeddings.create(
        model=settings.embedding_model,
        input=text.strip()[:8000],
    )
    return response.data[0].embedding


async def embed_texts(texts: List[str]) -> List[List[float]]:
    """Generate embeddings for multiple texts."""
    texts = [t.strip()[:8000] if t else "" for t in texts]
    texts = [t or " " for t in texts]
    if not texts:
        return []
    response = await client.embeddings.create(
        model=settings.embedding_model,
        input=texts,
    )
    sorted_data = sorted(response.data, key=lambda x: x.index)
    return [d.embedding for d in sorted_data]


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
