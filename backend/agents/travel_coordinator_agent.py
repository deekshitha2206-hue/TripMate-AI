
from schemas.agent_state import TravelState


def travel_coordinator_agent(state: TravelState) -> dict:
    """Coordinate the travel planning agents and prepare a final plan."""

    destination = state.get("destination", "Goa")
    attractions = state.get("attractions", [])
    accommodation_options = state.get("accommodation_options", [])
    budget_breakdown = state.get("budget_breakdown", {})
    itinerary = state.get("itinerary", [])

    final_plan = f"""
TripMate AI - Travel Plan
Destination: {destination}

Places to Visit:
{chr(10).join(attractions)}

Accommodation:
{chr(10).join(accommodation_options)}

Budget Breakdown:
{budget_breakdown}

Itinerary:
{chr(10).join(itinerary)}
"""

    return {"final_plan": final_plan}


if __name__ == "__main__":
    sample_state: TravelState = {
        "destination": "Goa",
        "attractions": ["Baga Beach", "Fort Aguada"],
        "accommodation_options": ["Budget hotel in Goa"],
        "budget_breakdown": {"total_budget": 9500},
        "itinerary": ["Day 1: Visit Baga Beach", "Day 2: Visit Fort Aguada"]
    }

    result = travel_coordinator_agent(sample_state)

    print("Travel Coordinator Agent executed successfully!")
    print(result["final_plan"])
