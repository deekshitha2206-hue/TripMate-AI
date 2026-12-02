
from langgraph.graph import StateGraph, START, END

from schemas.agent_state import TravelState
from agents.destination_agent import destination_research_agent
from agents.budget_agent import budget_agent
from agents.itinerary_agent import itinerary_agent
from agents.accommodation_agent import accommodation_agent
from agents.travel_coordinator_agent import travel_coordinator_agent
from tools.travel_tools import calculate_budget


def route_by_budget(state: TravelState) -> str:
    """Choose a planning path based on the travel budget."""
    if state.get("budget", 0) <= 10000:
        return "budget_focused"
    return "standard"


def budget_focused_planner(state: TravelState) -> dict:
    """Create a budget-focused travel plan."""
    budget = state.get("budget", 9500)

    result = calculate_budget(
        hotel_cost=budget * 0.45,
        food_cost=budget * 0.25,
        transport_cost=budget * 0.20,
        activity_cost=budget * 0.10
    )

    return {
        "budget_breakdown": result,
        "planning_mode": "Budget-focused"
    }


def standard_planner(state: TravelState) -> dict:
    """Create a standard travel plan."""
    result = budget_agent(state)

    return {
        "budget_breakdown": result["budget_breakdown"],
        "planning_mode": "Standard"
    }


# Create the LangGraph workflow
workflow = StateGraph(TravelState)

# Register all five agents and planning nodes
workflow.add_node("destination_research", destination_research_agent)
workflow.add_node("budget_focused_planning", budget_focused_planner)
workflow.add_node("standard_planning", standard_planner)
workflow.add_node("accommodation_planning", accommodation_agent)
workflow.add_node("itinerary_planning", itinerary_agent)
workflow.add_node("travel_coordinator", travel_coordinator_agent)

# Define execution order
workflow.add_edge(START, "destination_research")

# Conditional budget routing
workflow.add_conditional_edges(
    "destination_research",
    route_by_budget,
    {
        "budget_focused": "budget_focused_planning",
        "standard": "standard_planning"
    }
)

# Connect budget paths to accommodation planning
workflow.add_edge("budget_focused_planning", "accommodation_planning")
workflow.add_edge("standard_planning", "accommodation_planning")

# Continue to itinerary planning
workflow.add_edge("accommodation_planning", "itinerary_planning")

# Send all collected information to the coordinator
workflow.add_edge("itinerary_planning", "travel_coordinator")

# End workflow
workflow.add_edge("travel_coordinator", END)

# Compile workflow
travel_app = workflow.compile()


if __name__ == "__main__":
    initial_state: TravelState = {
        "destination": "Goa",
        "budget": 9500,
        "travelers": 2,
        "interests": ["Beaches", "History"]
    }

    result = travel_app.invoke(initial_state)

    print("\nTripMate AI - Multi-Agent Workflow")
    print("-----------------------------------")
    print("Planning Mode:", result["planning_mode"])
    print("\nFinal Travel Plan:")
    print(result["final_plan"])
