

import json
from langgraph.types import interrupt
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.tools import tool
from pydantic import BaseModel, Field


# 1. Validate hiring requirements
def validate_requirements(state):
    """Check whether required hiring details are available."""

    required_fields = ["role", "location", "experience"]

    missing = [
        field for field in required_fields
        if not state.get(field)
    ]

    return {
        "missing_fields": missing,
        "clarification_needed": bool(missing)
    }


# 2. Ask for missing information
def clarification_node(state):
    """Pause execution and request missing information."""

    missing = state.get("missing_fields", [])

    answers = interrupt({
        "message": "Please provide the missing hiring information.",
        "missing_fields": missing
    })

    return {
        **answers
    }


# 3. Direct API search node (kept for compatibility)
def search_jobs_node(state):
    """Fetch real job listings from the Jobs API."""

    from tools.jobs_api import search_jobs

    result = search_jobs(
        role=state.get("role", ""),
        location=state.get("location", ""),
        experience=state.get("experience", "")
    )

    if result.get("error"):
        return {
            "errors": [result["error"]],
            "jobs": [],
            "total_found": 0
        }

    return {
        "jobs": result.get("jobs", []),
        "total_found": result.get("total_found", 0),
        "errors": []
    }


# 4. Structured market analysis schema
class MarketAnalysis(BaseModel):
    market_summary: str = Field(
        description="Summary of the job market based on supplied postings"
    )
    demand_level: str = Field(
        description="Estimated demand: High, Medium, Low, or Insufficient data"
    )
    key_skills: list[str] = Field(
        description="Skills appearing in the supplied job postings"
    )
    salary_insights: str = Field(
        description="Salary observations, or state that salary data is unavailable"
    )
    hiring_difficulty: str = Field(
        description="Hiring difficulty and evidence behind the assessment"
    )
    recommendations: list[str] = Field(
        description="Practical recommendations for the hiring team"
    )
    evidence_notes: list[str] = Field(
        description="Limitations and evidence supporting the analysis"
    )


# 5. Analyze the fetched job records
def market_analysis_node(state):
    load_dotenv()

    jobs = state.get("jobs", [])

    if not jobs:
        return {
            "market_analysis": {
                "market_summary": "No job postings were returned for analysis.",
                "demand_level": "Insufficient data",
                "key_skills": [],
                "salary_insights": "No salary data available.",
                "hiring_difficulty": "Cannot assess without job postings.",
                "recommendations": [
                    "Broaden the search or retry the job API."
                ],
                "evidence_notes": [
                    "No job records were available."
                ]
            }
        }

    llm = ChatGroq(
        model="openai/gpt-oss-120b",
        temperature=0
    )

    structured_llm = llm.with_structured_output(MarketAnalysis)

    job_data = json.dumps(
        jobs[:20],
        ensure_ascii=False,
        default=str
    )

    prompt = f"""
You are a careful talent market research analyst.

Analyze ONLY the actual job records supplied below.

HIRING REQUEST
Role: {state.get("role")}
Location: {state.get("location")}
Experience: {state.get("experience")}
Hiring volume: {state.get("hiring_volume", "Not specified")}

DATA COUNTS
API-reported total matches: {state.get("total_found", 0)}
Records actually analyzed: {len(jobs[:20])}

JOB RECORDS
{job_data}

STRICT EVIDENCE RULES

1. Count relevant jobs by inspecting each supplied job record.
2. Never invent skills, frameworks, companies or experience requirements.
3. Mention a skill only if it appears in the supplied job data.
4. Do not infer experience requirements from job titles alone.
5. Do not claim a job matches the requested experience unless
   its record explicitly supports that conclusion.
6. If descriptions are missing, clearly disclose this limitation.
7. Never invent salary figures or salary benchmarks.
8. Distinguish API-reported total matches from records actually analyzed.
9. Explain demand and hiring difficulty cautiously because the
   sample may not represent the entire market.
10. In evidence_notes, refer to actual job titles or companies
    wherever the supplied records support the observation.

Return the requested structured analysis.
"""

    try:
        analysis = structured_llm.invoke(prompt)

        return {
            "market_analysis": analysis.model_dump()
        }

    except Exception as error:
        return {
            "market_analysis": {},
            "errors": state.get("errors", []) + [
                f"Market analysis failed: {str(error)}"
            ]
        }


# 6. Job search tool for the AI agent
@tool
def search_job_market(role: str, location: str, experience: str) -> str:
    """Search real job postings for a role, location and experience range."""

    from tools.jobs_api import search_jobs

    result = search_jobs(
        role=role,
        location=location,
        experience=experience
    )

    return json.dumps(
        result,
        ensure_ascii=False,
        default=str
    )


# 7. AI agent decides which search tool to call
def agent_search_node(state):
    load_dotenv()

    llm = ChatGroq(
        model="openai/gpt-oss-120b",
        temperature=0
    )

    agent = llm.bind_tools([search_job_market])

    prompt = f"""
You are a talent market research agent.

Find real job postings for this hiring request.

Role: {state.get("role")}
Location: {state.get("location")}
Experience: {state.get("experience")}
Hiring volume: {state.get("hiring_volume", "Not specified")}

Use the search_job_market tool.
Choose the correct arguments.
Never invent job postings.
"""

    errors = []

    try:
        response = agent.invoke(prompt)

        if not response.tool_calls:
            return {
                "jobs": [],
                "total_found": 0,
                "errors": [
                    "The AI did not select a job-search tool."
                ]
            }

        tool_call = response.tool_calls[0]

        if tool_call["name"] != "search_job_market":
            return {
                "jobs": [],
                "total_found": 0,
                "errors": [
                    "Unexpected tool selected by the AI."
                ]
            }

        # Retry the API call once if it fails
        for attempt in range(2):
            try:
                tool_result = search_job_market.invoke(
                    tool_call["args"]
                )

                result = json.loads(tool_result)

                if result.get("error"):
                    raise RuntimeError(result["error"])

                return {
                    "jobs": result.get("jobs", []),
                    "total_found": result.get("total_found", 0),
                    "errors": errors,
                    "agent_decision": {
                        "tool_selected": tool_call["name"],
                        "tool_arguments": tool_call["args"],
                        "attempts": attempt + 1
                    }
                }

            except Exception as error:
                errors.append(
                    f"Search attempt {attempt + 1} failed: {str(error)}"
                )

        return {
            "jobs": [],
            "total_found": 0,
            "errors": errors,
            "agent_decision": {
                "tool_selected": tool_call["name"],
                "tool_arguments": tool_call["args"],
                "attempts": 2
            }
        }

    except Exception as error:
        return {
            "jobs": [],
            "total_found": 0,
            "errors": errors + [
                f"Agent execution failed: {str(error)}"
            ]
        }
