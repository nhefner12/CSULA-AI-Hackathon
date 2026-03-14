"""Community Builder Agent: detect underserved interest cluster, suggest new micro-community."""
import json
from openai import AsyncOpenAI
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from config import settings
from models.user import User, UserInterest
from models.club import Club
from schemas.recommendations import SuggestedCommunity

client = AsyncOpenAI(api_key=settings.openai_api_key)


async def run_community_builder_agent(
    db: AsyncSession,
    user_id: int,
    interest_tags: list[str],
    top_n_students: int = 8,
) -> SuggestedCommunity | None:
    """
    Find students with overlapping niche interests that lack a dedicated club.
    Return suggestion with topic, name, member list, launch text.
    """
    # Get all clubs' focus (categories + names/descriptions) to see what's covered
    clubs_result = await db.execute(select(Club).limit(100))
    clubs = clubs_result.scalars().all()
    covered_topics = set()
    for c in clubs:
        covered_topics.add((c.category or "").lower())
        covered_topics.add((c.name or "").lower())

    # Get current user's interests
    my_tags = set(t.lower() for t in interest_tags if t)

    # Find other users who share at least 2 interests with this user
    all_users = (await db.execute(select(User).where(User.id != user_id))).scalars().all()
    candidates = []
    for u in all_users:
        interests_result = await db.execute(select(UserInterest).where(UserInterest.user_id == u.id))
        their_tags = set(i.tag.lower() for i in interests_result.scalars().all())
        overlap = my_tags & their_tags
        if len(overlap) >= 1:
            candidates.append((len(overlap), u))

    candidates.sort(key=lambda x: -x[0])
    member_users = [u for _, u in candidates[:top_n_students]]
    if len(member_users) < 2:
        return None

    # Identify a niche: e.g. "AI + healthcare" that might not have a club
    overlap_tags = set()
    for _, u in candidates[:5]:
        interests_result = await db.execute(select(UserInterest).where(UserInterest.user_id == u.id))
        for i in interests_result.scalars().all():
            overlap_tags.add(i.tag.lower())
    niche_topic = ", ".join(sorted(overlap_tags)[:4]) if overlap_tags else "shared interests"

    # Check if this niche is already well covered
    niche_lower = niche_topic.lower()
    if any(niche_lower in ct for ct in covered_topics):
        return None

    # LLM: suggest name and launch text
    try:
        prompt = f"""Niche topic: {niche_topic}. Members (names): {[u.name for u in member_users]}.
Suggest a short club/group name (3-5 words) and 1-2 sentence launch text for forming this micro-community. Output JSON: {{"name": "...", "launch_text": "...", "reason": "one sentence why this niche matters"}}."""
        r = await client.chat.completions.create(
            model=settings.llm_model,
            messages=[{"role": "user", "content": prompt}],
            temperature=0.5,
            max_tokens=200,
        )
        content = r.choices[0].message.content or "{}"
        if "```" in content:
            content = content.split("```")[1].replace("json", "").strip()
        data = json.loads(content)
        name = data.get("name") or f"{niche_topic} Group"
        launch_text = data.get("launch_text") or f"Join others interested in {niche_topic}."
        reason = data.get("reason") or "Shared interests with no dedicated club yet."
    except Exception:
        name = f"{niche_topic} Group"
        launch_text = f"Join others interested in {niche_topic}."
        reason = "We found several students with overlapping interests and no existing club."

    return SuggestedCommunity(
        topic=niche_topic,
        suggested_name=name,
        member_count=len(member_users),
        member_names=[u.name for u in member_users],
        launch_text=launch_text,
        reason=reason,
    )
