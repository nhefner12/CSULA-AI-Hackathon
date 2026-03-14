from pydantic import BaseModel
from typing import List, Optional


class OnboardingRequest(BaseModel):
    name: str
    email: Optional[str] = None
    major: Optional[str] = None
    year: Optional[str] = None
    interests: str  # freeform text
    goals: Optional[str] = None
    favorite_topics: Optional[str] = None
    what_they_want: Optional[str] = None  # what they want to find


class InterestTag(BaseModel):
    tag: str
    confidence_score: float


class ProfileResponse(BaseModel):
    user_id: int
    name: str
    interests: List[InterestTag]
    goals: Optional[str] = None
    collaboration_style: Optional[str] = None
    profile_summary: Optional[str] = None


class OnboardingResponse(BaseModel):
    profile: ProfileResponse
    message: str = "Profile created. Fetch recommendations next."
