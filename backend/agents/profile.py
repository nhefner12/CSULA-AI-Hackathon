"""Profile Agent: freeform onboarding input -> structured profile + embedding."""
import json
from openai import AsyncOpenAI
from sqlalchemy.ext.asyncio import AsyncSession

from config import settings
from models.user import User, UserInterest, UserEmbedding
from schemas.onboarding import OnboardingRequest, OnboardingResponse, ProfileResponse, InterestTag
from services.embeddings import embed_text, embedding_to_json

client = AsyncOpenAI(api_key=settings.openai_api_key)

PROFILE_SYSTEM = """You are a campus profile extraction agent. Given a student's freeform input from onboarding, output a JSON object with:
- interests: list of objects, each with "tag" (normalized interest/skill, e.g. "machine learning", "Python", "sports analytics") and "confidence_score" (0.0 to 1.0)
- goals: short string summarizing career/participation goals
- collaboration_style: one of "builder", "researcher", "designer", "organizer", or "mixed"
- profile_summary: 2-4 sentences summarizing the student for semantic matching (interests, goals, what they want to find). No fluff.

Infer adjacent interests (e.g. "basketball" + "Python" -> also "sports analytics"). Keep tags lowercase and concise. Output only valid JSON."""


async def run_profile_agent(db: AsyncSession, body: OnboardingRequest) -> OnboardingResponse | None:
    raw = f"""
Name: {body.name}
Major: {body.major or 'Not specified'}
Year: {body.year or 'Not specified'}
Interests (freeform): {body.interests}
Goals: {body.goals or 'Not specified'}
Favorite topics: {body.favorite_topics or 'Not specified'}
What they want to find: {body.what_they_want or 'Not specified'}
"""
    try:
        response = await client.chat.completions.create(
            model=settings.llm_model,
            messages=[
                {"role": "system", "content": PROFILE_SYSTEM},
                {"role": "user", "content": raw.strip()},
            ],
            temperature=0.3,
        )
        content = response.choices[0].message.content.strip()
        # Strip markdown code block if present
        if content.startswith("```"):
            content = content.split("```")[1]
            if content.startswith("json"):
                content = content[4:]
        data = json.loads(content)
    except Exception as e:
        # Fallback: use raw interests as single tag
        data = {
            "interests": [{"tag": t.strip(), "confidence_score": 0.8} for t in body.interests.split(",") if t.strip()][:15],
            "goals": body.goals or "",
            "collaboration_style": "mixed",
            "profile_summary": f"Interests: {body.interests}. Goals: {body.goals or 'Not specified'}.",
        }

    user = User(
        name=body.name,
        email=body.email,
        major=body.major,
        year=body.year,
        bio=body.interests,
        goals=data.get("goals") or body.goals,
    )
    db.add(user)
    await db.flush()

    for item in data.get("interests", [])[:20]:
        tag = item.get("tag") or item if isinstance(item, str) else ""
        conf = float(item.get("confidence_score", 0.8)) if isinstance(item, dict) else 0.8
        if tag:
            db.add(UserInterest(user_id=user.id, tag=tag, confidence_score=conf))

    profile_summary = data.get("profile_summary") or f"Interests: {body.interests}. Goals: {body.goals or 'N/A'}."
    try:
        emb = await embed_text(profile_summary)
        db.add(
            UserEmbedding(
                user_id=user.id,
                profile_summary=profile_summary,
                embedding=embedding_to_json(emb),
            )
        )
    except Exception:
        db.add(
            UserEmbedding(
                user_id=user.id,
                profile_summary=profile_summary,
                embedding=None,
            )
        )

    interest_tags = []
    for item in data.get("interests", [])[:20]:
        tag = item.get("tag") or (item if isinstance(item, str) else "")
        if tag:
            conf = float(item.get("confidence_score", 0.8)) if isinstance(item, dict) else 0.8
            interest_tags.append(InterestTag(tag=tag, confidence_score=conf))

    profile = ProfileResponse(
        user_id=user.id,
        name=user.name,
        interests=interest_tags,
        goals=data.get("goals") or user.goals,
        collaboration_style=data.get("collaboration_style"),
        profile_summary=profile_summary,
    )
    return OnboardingResponse(profile=profile, message="Profile created. Fetch recommendations next.")
