
from langgraph.graph import StateGraph, START, END
from langgraph.types import interrupt, Command
from langgraph.checkpoint.memory import MemorySaver

from schemas.agent_state import TravelState


def human_approval_node(state: TravelState) -> dict:
    """Pause the workflow and wait for human approval."""

    decision = interrupt({
        "message": "Please review the travel plan and approve or reject it.",
        "travel_plan": state.get("final_plan", "")
    })

    if str(decision).strip().lower() in ["yes", "y"]:
        return {"approval_status": "approved"}

    return {"approval_status": "rejected"}


# Create the LangGraph workflow
workflow = StateGraph(TravelState)

workflow.add_node("human_approval", human_approval_node)

workflow.add_edge(START, "human_approval")
workflow.add_edge("human_approval", END)

# Enable checkpointing to support pause and resume
memory = MemorySaver()

travel_app = workflow.compile(checkpointer=memory)


if __name__ == "__main__":

    config = {
        "configurable": {
            "thread_id": "tripmate-approval-1"
        }
    }

    initial_state: TravelState = {
        "final_plan": """
        Destination: Goa
        Day 1: Visit Baga Beach.
        Day 2: Visit Fort Aguada.
        Day 3: Visit Dudhsagar Falls.
        """
    }

    # Start workflow - it pauses at human approval
    print("\nStarting TripMate AI approval workflow...")

    result = travel_app.invoke(initial_state, config=config)

    print("\nWorkflow paused for human approval.")
    print("Travel Plan:")
    print(result["__interrupt__"][0].value["travel_plan"])

    # Get human decision
    decision = input("\nApprove this plan? (yes/no): ")

    # Resume workflow with human decision
    result = travel_app.invoke(
        Command(resume=decision),
        config=config
    )

    print("\nWorkflow resumed successfully!")
    print("Approval Status:", result["approval_status"])
