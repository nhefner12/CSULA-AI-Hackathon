"""Google Gemini (AI Studio) API: embeddings + text generation."""
import asyncio
from typing import List

import google.generativeai as genai

from config import settings


def _configure() -> None:
    if settings.gemini_api_key:
        genai.configure(api_key=settings.gemini_api_key)


def _embed_sync(text: str) -> List[float]:
    _configure()
    if not settings.gemini_api_key:
        return []
    result = genai.embed_content(
        model=settings.embedding_model,
        content=text.strip()[:8000] or " ",
        task_type="retrieval_document",
    )
    return list(result["embedding"])


async def embed_text(text: str) -> List[float]:
    if not text or not text.strip():
        return []
    return await asyncio.to_thread(_embed_sync, text)


async def embed_texts(texts: List[str]) -> List[List[float]]:
    texts = [t.strip()[:8000] if t else "" for t in texts]
    texts = [t or " " for t in texts]
    if not texts:
        return []
    return await asyncio.gather(*[embed_text(t) for t in texts])


def _generate_sync(
    user_prompt: str,
    *,
    system_instruction: str | None = None,
    temperature: float = 0.3,
    max_output_tokens: int = 1024,
) -> str:
    _configure()
    if not settings.gemini_api_key:
        raise ValueError("GEMINI_API_KEY is not set")
    gen_cfg = genai.types.GenerationConfig(
        temperature=temperature,
        max_output_tokens=max_output_tokens,
    )

    def _run(with_system: bool) -> str:
        kwargs = {}
        if with_system and system_instruction is not None:
            kwargs["system_instruction"] = system_instruction
        model = genai.GenerativeModel(settings.llm_model, **kwargs)
        prompt = user_prompt
        if not with_system and system_instruction is not None:
            prompt = f"{system_instruction}\n\n{user_prompt}"
        response = model.generate_content(
            prompt,
            generation_config=gen_cfg,
        )
        try:
            text = (response.text or "").strip()
        except (ValueError, AttributeError):
            text = ""
        if not text and response.candidates:
            parts = response.candidates[0].content.parts
            text = "".join(getattr(p, "text", "") for p in parts)
        return text.strip()

    try:
        return _run(True)
    except Exception:
        if system_instruction is None:
            raise
        return _run(False)


async def generate_text(
    user_prompt: str,
    *,
    system_instruction: str | None = None,
    temperature: float = 0.3,
    max_output_tokens: int = 1024,
) -> str:
    return await asyncio.to_thread(
        _generate_sync,
        user_prompt,
        system_instruction=system_instruction,
        temperature=temperature,
        max_output_tokens=max_output_tokens,
    )
