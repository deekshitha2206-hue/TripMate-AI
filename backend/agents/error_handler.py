
def safe_evaluate_travel_plan(state: dict) -> dict:
    """Safely evaluate a travel plan and handle unexpected errors."""

    try:
        from agents.evaluation_agent import evaluate_travel_plan

        if not isinstance(state, dict):
            raise TypeError("Travel state must be a dictionary.")

        budget = state.get("budget")

        if budget is not None and budget <= 0:
            raise ValueError("Travel budget must be greater than zero.")

        result = evaluate_travel_plan(state)

        return {
            "success": True,
            "result": result,
            "error": None
        }

    except (TypeError, ValueError) as error:
        return {
            "success": False,
            "result": None,
            "error": str(error)
        }

    except Exception as error:
        return {
            "success": False,
            "result": None,
            "error": f"Unexpected error: {error}"
        }


if __name__ == "__main__":

    test_state = {
        "destination": "Goa",
        "budget": -5000
    }

    response = safe_evaluate_travel_plan(test_state)

    print("Error Handling Test")
    print("Success:", response["success"])
    print("Error:", response["error"])
