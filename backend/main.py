
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List

from schemas.travel import TravelRequest
from agents.travel_workflow import travel_app


app = FastAPI(
    title="TripMate AI",
    description="Multi-Agent AI Travel Planning Assistant",
    version="1.0.0"
)


class TravelPlanResponse(BaseModel):
    destination: str
    planning_mode: str
    attractions: List[str]
    accommodation_options: List[str]
    budget_breakdown: dict
    itinerary: List[str]
    final_plan: str


@app.get("/")
def home():
    return {
        "message": "TripMate AI API is running",
        "status": "success"
    }


@app.post("/plan", response_model=TravelPlanResponse)
def create_travel_plan(request: TravelRequest):
    """Generate a travel plan using the multi-agent workflow."""

    try:
        travel_details = request.model_dump()

        result = travel_app.invoke(travel_details)

        return {
            "destination": result.get("destination", request.destination),
            "planning_mode": result.get("planning_mode", "Standard"),
            "attractions": result.get("attractions", []),
            "accommodation_options": result.get(
                "accommodation_options", []
            ),
            "budget_breakdown": result.get("budget_breakdown", {}),
            "itinerary": result.get("itinerary", []),
            "final_plan": result.get("final_plan", "")
        }

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Travel planning failed: {str(error)}"
        )
