"""Matchmaking Agent: profile + candidates -> ranked matches with explanations."""
from openai import AsyncOpenAI
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from config import settings
from models.user import User
from models.club import Club
from models.event import Event
from models.project import Project
from schemas.recommendations import MatchItem

client = AsyncOpenAI(api_key=settings.openai_api_key)


async def run_matchmaking_agent(
    db: AsyncSession,
    user_id: int,
    club_candidates: list,
    event_candidates: list,
    project_candidates: list,
    user_candidates: list,
    max_per_type: int = 5,
) -> tuple[list[MatchItem], list[MatchItem], list[MatchItem]]:
    """Rank and explain. Returns (communities, collaborators, opportunities)."""
    user_result = await db.execute(select(User).where(User.id == user_id))
    user = user_result.scalar_one_or_none()
    if not user:
        return [], [], []

    def make_items(candidates, target_type, get_title, get_snippet, get_id):
        items = []
        for score, obj in candidates[:max_per_type]:
            title = get_title(obj)
            snippet = get_snippet(obj)
            tid = get_id(obj)
            explanation = f"Match score {score:.0%} based on your profile and interests."
            items.append(
                MatchItem(
                    target_type=target_type,
                    target_id=tid,
                    title=title,
                    snippet=snippet,
                    score=round(score * 100, 1),
                    explanation=explanation,
                    metadata=None,
                )
            )
        return items

    # Optional: batch LLM call to generate richer explanations (for demo we keep it simple)
    communities = make_items(
        club_candidates,
        "club",
        lambda c: c.name,
        lambda c: (c.description or "")[:200],
        lambda c: c.id,
    )
    opportunities_events = make_items(
        event_candidates,
        "event",
        lambda e: e.title,
        lambda e: (e.description or "")[:200],
        lambda e: e.id,
    )
    opportunities_projects = make_items(
        project_candidates,
        "project",
        lambda p: p.title,
        lambda p: (p.description or "")[:200],
        lambda p: p.id,
    )
    opportunities = (opportunities_events + opportunities_projects)[:max_per_type * 2]
    collaborators = make_items(
        user_candidates,
        "user",
        lambda u: u.name,
        lambda u: (u.bio or "")[:200],
        lambda u: u.id,
    )

    # Add LLM-generated explanations for top 3 per category if API available
    try:
        for item in (communities + collaborators + opportunities)[:12]:
            item.explanation = await _generate_explanation(user, item)
    except Exception:
        pass

    return communities, collaborators, opportunities


async def _generate_explanation(user: User, item: MatchItem) -> str:
    prompt = f"""Student: {user.name}. Bio/goals: {user.bio or ''} {user.goals or ''}.
Matched item: [{item.target_type}] {item.title}. Snippet: {item.snippet or ''}.
In one sentence, explain why this match makes sense for the student. Be specific (e.g. mention interests). No preamble."""
    try:
        r = await client.chat.completions.create(
            model=settings.llm_model,
            messages=[{"role": "user", "content": prompt}],
            temperature=0.3,
            max_tokens=100,
        )
        return (r.choices[0].message.content or item.explanation).strip()
    except Exception:
        return item.explanation
