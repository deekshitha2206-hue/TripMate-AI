
from schemas.agent_state import TravelState
from tools.travel_tools import search_destinations


def destination_research_agent(state: TravelState) -> dict:
    """Find attractions and update the shared travel state."""

    destination = state.get("destination", "Goa")

    result = search_destinations(destination)

    return {
        "attractions": result["places"]
    }


if __name__ == "__main__":
    sample_state: TravelState = {
        "destination": "Goa",
        "budget": 9500,
        "travelers": 2,
        "interests": ["Beaches", "History"]
    }

    updated_state = destination_research_agent(sample_state)

    print("Destination Agent executed successfully!")
    print("Destination:", sample_state["destination"])
    print("Attractions found:", updated_state["attractions"])
