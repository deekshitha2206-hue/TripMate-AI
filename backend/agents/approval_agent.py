
from schemas.agent_state import TravelState


def approval_agent(state: TravelState) -> dict:
    """Pause the travel plan for human approval."""

    final_plan = state.get("final_plan", "")

    print("\n========== TRAVEL PLAN APPROVAL ==========")
    print(final_plan)

    approval = input("\nDo you approve this travel plan? (yes/no): ")
    approval = approval.strip().lower()

    if approval in ["yes", "y"]:
        print("\nTravel plan approved!")
        return {"approval_status": "approved"}

    print("\nTravel plan rejected!")
    return {"approval_status": "rejected"}


if __name__ == "__main__":
    sample_state: TravelState = {
        "final_plan": "Destination: Goa\nDay 1: Visit Baga Beach."
    }

    result = approval_agent(sample_state)
    print("Approval Status:", result["approval_status"])
