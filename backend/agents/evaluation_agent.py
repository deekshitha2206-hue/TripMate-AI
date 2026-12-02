
from schemas.agent_state import TravelState


def evaluate_travel_plan(state: TravelState) -> dict:
    """Evaluate the generated travel plan."""

    errors = []
    score = 0

    destination = state.get("destination")
    attractions = state.get("attractions", [])
    itinerary = state.get("itinerary", [])
    budget_breakdown = state.get("budget_breakdown", {})
    final_plan = state.get("final_plan", "")

    # Check destination
    if destination:
        score += 20
    else:
        errors.append("Destination is missing.")

    # Check attractions
    if attractions:
        score += 20
    else:
        errors.append("No attractions found.")

    # Check itinerary
    if itinerary:
        score += 20
    else:
        errors.append("Itinerary is missing.")

    # Check budget
    if budget_breakdown and budget_breakdown.get("total_budget", 0) > 0:
        score += 20
    else:
        errors.append("Valid budget breakdown is missing.")

    # Check final plan
    if final_plan.strip():
        score += 20
    else:
        errors.append("Final travel plan is missing.")

    status = "Passed" if not errors else "Failed"

    return {
        "evaluation_score": score,
        "evaluation_status": status,
        "evaluation_errors": errors
    }


if __name__ == "__main__":

    sample_state: TravelState = {
        "destination": "Goa",
        "attractions": [
            "Baga Beach",
            "Fort Aguada",
            "Dudhsagar Falls"
        ],
        "itinerary": [
            "Day 1: Visit Baga Beach.",
            "Day 2: Visit Fort Aguada."
        ],
        "budget_breakdown": {
            "total_budget": 9500
        },
        "final_plan": "TripMate AI travel plan for Goa."
    }

    try:
        result = evaluate_travel_plan(sample_state)

        print("Agent Evaluation Completed!")
        print("Evaluation Score:", result["evaluation_score"], "/ 100")
        print("Evaluation Status:", result["evaluation_status"])
        print("Errors:", result["evaluation_errors"])

    except Exception as error:
        print("Evaluation Error:", str(error))
