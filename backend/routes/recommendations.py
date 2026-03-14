from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from models.database import get_db
from models.user import User, UserInterest
from schemas.recommendations import RecommendationsResponse
from agents.discovery import run_discovery_agent
from agents.matchmaking import run_matchmaking_agent
from agents.community_builder import run_community_builder_agent

router = APIRouter(prefix="/recommendations", tags=["recommendations"])


@router.get("/{user_id}", response_model=RecommendationsResponse)
async def get_recommendations(
    user_id: int,
    include_community_suggestion: bool = True,
    db: AsyncSession = Depends(get_db),
):
    """Run Discovery -> Matchmaking -> optionally Community Builder. Return ranked matches."""
    club_cands, event_cands, project_cands, user_cands = await run_discovery_agent(db, user_id)

    communities, collaborators, opportunities = await run_matchmaking_agent(
        db, user_id, club_cands, event_cands, project_cands, user_cands
    )

    suggested_community = None
    if include_community_suggestion:
        result = await db.execute(select(UserInterest).where(UserInterest.user_id == user_id))
        interest_tags = [i.tag for i in result.scalars().all()]
        suggested_community = await run_community_builder_agent(db, user_id, interest_tags)

    return RecommendationsResponse(
        communities=communities,
        collaborators=collaborators,
        opportunities=opportunities,
        suggested_community=suggested_community,
    )
