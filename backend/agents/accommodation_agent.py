

from schemas.agent_state import TravelState


def accommodation_agent(state: TravelState) -> dict:
    """Suggest accommodation options based on the allocated hotel budget."""

    destination = state.get("destination", "Goa")
    budget = state.get("budget", 9500)
    travelers = state.get("travelers", 1)

    # Use the hotel budget allocated by the planning agent
    budget_breakdown = state.get("budget_breakdown", {})
    hotel_budget = budget_breakdown.get("hotel", budget * 0.40)

    accommodation_options = [
        f"Budget hotel in {destination} for {travelers} traveler(s) - Estimated budget: ₹{hotel_budget:.0f}",
        f"Guest house in {destination} - Estimated budget: ₹{hotel_budget:.0f}"
    ]

    return {
        "accommodation_options": accommodation_options
    }


if __name__ == "__main__":
    sample_state: TravelState = {
        "destination": "Goa",
        "budget": 9500,
        "travelers": 2,
        "budget_breakdown": {
            "hotel": 4275
        }
    }

    result = accommodation_agent(sample_state)

    print("Accommodation Agent executed successfully!")
    print("Accommodation options:")
    for option in result["accommodation_options"]:
        print(option)
