"""Discovery Agent: user profile + embedding -> candidate clubs, events, projects, users."""
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from models.user import User, UserEmbedding
from models.club import Club
from models.event import Event
from models.project import Project
from services.embeddings import json_to_embedding, cosine_similarity


async def run_discovery_agent(
    db: AsyncSession,
    user_id: int,
    top_k: int = 15,
) -> tuple[list, list, list, list]:
    """Return (club_candidates, event_candidates, project_candidates, user_candidates)."""
    # Get user embedding
    result = await db.execute(
        select(UserEmbedding).where(UserEmbedding.user_id == user_id)
    )
    ue = result.scalar_one_or_none()
    if not ue or not ue.embedding:
        return [], [], [], []
    user_emb = json_to_embedding(ue.embedding)
    if not user_emb:
        return [], [], [], []

    # Fetch all entities with embeddings
    clubs = (await db.execute(select(Club).where(Club.embedding.isnot(None)))).scalars().all()
    events = (await db.execute(select(Event).where(Event.embedding.isnot(None)))).scalars().all()
    projects = (await db.execute(select(Project).where(Project.embedding.isnot(None)))).scalars().all()
    users_result = await db.execute(
        select(UserEmbedding).where(UserEmbedding.user_id != user_id, UserEmbedding.embedding.isnot(None))
    )
    other_embeddings = users_result.scalars().all()

    def score_list(items, get_embedding):
        scored = []
        for item in items:
            emb = json_to_embedding(get_embedding(item))
            if not emb or len(emb) != len(user_emb):
                continue
            s = cosine_similarity(user_emb, emb)
            scored.append((s, item))
        scored.sort(key=lambda x: -x[0])
        return scored[:top_k]  # list of (score, item) for matchmaking

    club_candidates = score_list(clubs, lambda c: c.embedding)
    event_candidates = score_list(events, lambda e: e.embedding)
    project_candidates = score_list(projects, lambda p: p.embedding)

    # Other users: need User row for name
    user_candidates = []
    for ue in other_embeddings:
        emb = json_to_embedding(ue.embedding)
        if not emb or len(emb) != len(user_emb):
            continue
        s = cosine_similarity(user_emb, emb)
        user_candidates.append((s, ue))
    user_candidates.sort(key=lambda x: -x[0])
    user_candidates = user_candidates[:top_k]

    # Resolve User for each
    user_list = []
    for s, ue in user_candidates:
        r = await db.execute(select(User).where(User.id == ue.user_id))
        u = r.scalar_one_or_none()
        if u:
            user_list.append((s, u))

    return club_candidates, event_candidates, project_candidates, user_list
