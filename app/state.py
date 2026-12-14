
from typing import TypedDict, Any


class ScoutState(TypedDict, total=False):

    # User requirements
    role: str
    location: str
    experience: str
    hiring_volume: int

    # Human clarification
    missing_fields: list
    clarification_needed: bool
    clarification_response: str

    # Job API results
    jobs: list[dict[str, Any]]
    total_found: int

    # Analysis
    market_analysis: dict
    final_report: dict

    agent_decision: dict

    # Error handling
    retry_count: int
    errors: list
