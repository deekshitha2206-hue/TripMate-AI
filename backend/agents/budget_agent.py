
from schemas.agent_state import TravelState
from tools.travel_tools import calculate_budget


def budget_agent(state: TravelState) -> dict:
    """Calculate travel expenses and update shared state."""

    total_budget = state.get("budget", 9500)

    # Demo allocation of the total budget
    hotel_cost = total_budget * 0.40
    food_cost = total_budget * 0.20
    transport_cost = total_budget * 0.15
    activity_cost = total_budget * 0.25

    result = calculate_budget(
        hotel_cost,
        food_cost,
        transport_cost,
        activity_cost
    )

    return {
        "budget_breakdown": result
    }


if __name__ == "__main__":
    sample_state: TravelState = {
        "destination": "Goa",
        "budget": 9500,
        "travelers": 2,
        "interests": ["Beaches", "History"]
    }

    updated_state = budget_agent(sample_state)

    print("Budget Agent executed successfully!")
    print("Destination:", sample_state["destination"])
    print("Budget breakdown:", updated_state["budget_breakdown"])
