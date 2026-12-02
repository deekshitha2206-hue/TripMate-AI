
from typing import TypedDict, List


class TravelState(TypedDict, total=False):
    # User travel details
    destination: str
    start_date: str
    end_date: str
    budget: float
    travelers: int
    interests: List[str]

    # Information collected by agents
    attractions: List[str]
    accommodation_options: List[str]
    budget_breakdown: dict
    itinerary: List[str]

    # Human approval
    approval_status: str

    # Final response
    final_plan: str
    planning_mode: str
