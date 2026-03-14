from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from models.database import get_db
from schemas.onboarding import OnboardingRequest, OnboardingResponse
from agents.profile import run_profile_agent

router = APIRouter(prefix="/onboarding", tags=["onboarding"])


@router.post("", response_model=OnboardingResponse)
async def post_onboarding(
    body: OnboardingRequest,
    db: AsyncSession = Depends(get_db),
):
    """Create user and run Profile Agent to extract structured profile."""
    profile_result = await run_profile_agent(db, body)
    if not profile_result:
        raise HTTPException(status_code=500, detail="Profile extraction failed")
    return profile_result


