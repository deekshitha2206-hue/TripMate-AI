
from schemas.agent_state import TravelState


def itinerary_agent(state: TravelState) -> dict:
    """Create a simple day-wise travel itinerary."""

    destination = state.get("destination", "Goa")
    attractions = state.get("attractions", [])
    travelers = state.get("travelers", 1)

    itinerary = []

    for index, place in enumerate(attractions):
        day_number = index + 1
        itinerary.append(
            f"Day {day_number}: Visit {place} in {destination}."
        )

    return {
        "itinerary": itinerary
    }


if __name__ == "__main__":
    sample_state: TravelState = {
        "destination": "Goa",
        "travelers": 2,
        "attractions": [
            "Baga Beach",
            "Fort Aguada",
            "Dudhsagar Falls"
        ]
    }

    result = itinerary_agent(sample_state)

    print("Itinerary Agent executed successfully!")
    for day in result["itinerary"]:
        print(day)
