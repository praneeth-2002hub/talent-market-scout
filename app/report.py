
import json
from datetime import datetime


def generate_report(state):
    """Generate a structured talent market research report."""

    analysis = state.get("market_analysis", {})
    jobs = state.get("jobs", [])
    decision = state.get("agent_decision", {})

    report = {
        "report_title": "Talent Market Scout - Market Research Report",
        "generated_at": datetime.now().isoformat(timespec="seconds"),
        "hiring_request": {
            "role": state.get("role"),
            "location": state.get("location"),
            "experience": state.get("experience"),
            "hiring_volume": state.get("hiring_volume")
        },
        "search_summary": {
            "api_reported_total_matches": state.get("total_found", 0),
            "records_fetched": len(jobs),
            "tool_selected": decision.get("tool_selected"),
            "tool_arguments": decision.get("tool_arguments")
        },
        "market_analysis": analysis,
        "job_postings": jobs,
        "errors": state.get("errors", [])
    }

    return report


def save_report(report, filename="market_research_report.json"):
    """Save report as a JSON file."""

    with open(filename, "w", encoding="utf-8") as file:
        json.dump(report, file, indent=4, ensure_ascii=False)

    return filename
