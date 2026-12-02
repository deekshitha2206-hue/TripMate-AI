
from pydantic import BaseModel, Field
from typing import List


class TravelRequest(BaseModel):
    destination: str = Field(
        min_length=2,
        description="Travel destination"
    )

    start_date: str
    end_date: str

    budget: float = Field(gt=0)

    travelers: int = Field(gt=0, le=20)

    interests: List[str] = Field(
        min_length=1,
        description="Travel interests"
    )


class TravelPlan(BaseModel):
    destination: str
    summary: str
    places_to_visit: List[str]
    estimated_budget: float
    recommendations: List[str]
