from pydantic import BaseModel
from typing import List, Optional


class MatchItem(BaseModel):
    target_type: str  # club | event | project | user
    target_id: int
    title: str
    snippet: Optional[str] = None
    score: float
    explanation: str
    metadata: Optional[dict] = None


class SuggestedCommunity(BaseModel):
    topic: str
    suggested_name: str
    member_count: int
    member_names: List[str]
    launch_text: str
    reason: str


class RecommendationsResponse(BaseModel):
    communities: List[MatchItem] = []   # clubs
    collaborators: List[MatchItem] = []
    opportunities: List[MatchItem] = []  # events + projects
    suggested_community: Optional[SuggestedCommunity] = None
