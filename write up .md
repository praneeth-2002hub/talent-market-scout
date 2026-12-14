# Talent Market Scout Agent — Technical Write-up

## 1. Architecture

Talent Market Scout is an AI-powered job market research agent built using Python, LangGraph, LangChain, Groq and the Jobvetta Jobs API.

The application uses a LangGraph `StateGraph` to manage the workflow. A typed state maintains hiring requirements, retrieved job postings, tool decisions, market analysis and report data.

The workflow validates the hiring request, handles missing information, searches job postings through a LangChain tool and generates a structured market analysis using Groq's `openai/gpt-oss-120b` model.

Pydantic models are used to structure the market analysis output. The final report is exported as JSON and Markdown.

## 2. Human-in-the-Loop

When required hiring information is missing, the agent pauses using LangGraph's `interrupt()` mechanism.

For example, when experience is not provided, the agent asks the user for the missing requirement. Execution resumes using `Command(resume=...)` and a checkpointer maintains the workflow state.

Two sample runs demonstrate this:
- Clear request: all required information is provided upfront.
- Ambiguous request: the agent requests the missing experience requirement before continuing.

## 3. Failure Modes and Limitations

- Job API results may contain irrelevant or duplicate-like postings.
- Some job records do not specify experience, salary or required skills.
- The API-reported total may be much larger than the number of records actually retrieved.
- A limited sample cannot reliably represent the entire job market.
- External API availability and response quality affect the results.

The agent reports data limitations instead of presenting unsupported salary or demand estimates.

## 4. What's Next

- Implement conditional graph routing to retry searches when too few relevant postings are retrieved, with a maximum of two retries.
- Improve job relevance filtering and deduplication.
- Add Markdown report generation directly from structured output.
- Add additional job data sources for better market coverage.
- Develop a simple web interface for recruiters.
- Add fallback handling for malformed LLM responses.

## Technology Stack

Python | LangGraph | LangChain | Groq | Pydantic | Jobvetta Jobs API
