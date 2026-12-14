
from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import MemorySaver

from app.state import ScoutState
from app.nodes import (
    validate_requirements,
    clarification_node,
    agent_search_node,
    market_analysis_node
)


def route_after_validation(state: ScoutState):
    """Decide whether clarification is required."""

    if state.get("clarification_needed"):
        return "clarification"

    return "search_jobs"


def build_graph():

    workflow = StateGraph(ScoutState)

    # Register nodes
    workflow.add_node("validate", validate_requirements)
    workflow.add_node("clarification", clarification_node)
    workflow.add_node("search_jobs", agent_search_node)
    workflow.add_node("market_analysis", market_analysis_node) 

    # Define workflow
    workflow.add_edge(START, "validate")

    workflow.add_conditional_edges(
        "validate",
        route_after_validation,
        {
            "clarification": "clarification",
            "search_jobs": "search_jobs"
        }
    )

    workflow.add_edge("clarification", "search_jobs")
    workflow.add_edge("search_jobs", "market_analysis")
    workflow.add_edge("market_analysis", END) 

    # Enable pause and resume
    checkpointer = MemorySaver()

    return workflow.compile(checkpointer=checkpointer)


app = build_graph()
