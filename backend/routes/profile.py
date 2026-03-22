from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from models.database import get_db
from models.user import User
from schemas.onboarding import ProfileResponse, InterestTag

router = APIRouter(prefix="/profile", tags=["profile"])


@router.get("/{user_id}", response_model=ProfileResponse)
async def get_profile(user_id: int, db: AsyncSession = Depends(get_db)):
    """Return stored profile for a user (for profile screen)."""
    result = await db.execute(
        select(User)
        .where(User.id == user_id)
        .options(selectinload(User.interests), selectinload(User.embedding))
    )
    user = result.scalar_one_or_none()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    interests = [InterestTag(tag=i.tag, confidence_score=i.confidence_score) for i in user.interests]
    summary = user.embedding.profile_summary if user.embedding else None
    return ProfileResponse(
        user_id=user.id,
        name=user.name,
        interests=interests,
        goals=user.goals,
        collaboration_style=None,
        profile_summary=summary,
    )
