
from typing import List


def search_destinations(destination: str) -> dict:
    """Find popular tourist attractions for a destination."""

    travel_places = {
        "hyderabad": [
            "Charminar",
            "Golconda Fort",
            "Hussain Sagar"
        ],
        "goa": [
            "Baga Beach",
            "Fort Aguada",
            "Dudhsagar Falls"
        ],
        "paris": [
            "Eiffel Tower",
            "Louvre Museum",
            "Notre-Dame Cathedral"
        ]
    }

    places = travel_places.get(
        destination.lower(),
        ["Local museums", "Popular city attractions"]
    )

    return {
        "destination": destination,
        "places": places
    }


def calculate_budget(
    hotel_cost: float,
    food_cost: float,
    transport_cost: float,
    activity_cost: float
) -> dict:
    """Calculate estimated travel expenses."""

    total = (
        hotel_cost
        + food_cost
        + transport_cost
        + activity_cost
    )

    return {
        "hotel": hotel_cost,
        "food": food_cost,
        "transport": transport_cost,
        "activities": activity_cost,
        "total_budget": total
    }
