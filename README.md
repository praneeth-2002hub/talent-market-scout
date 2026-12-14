# Talent Market Scout Agent

An AI-powered Talent Market Research Agent built using **LangGraph, LangChain, Groq LLM, and the Jobvetta Jobs API**. The agent helps recruiters understand hiring trends by searching real job postings, analyzing market demand, identifying required skills, and generating a structured market research report.

## Project Overview

The Talent Market Scout Agent automates the initial stages of talent market research. It accepts a hiring request, identifies missing information, asks the user for clarification, searches relevant job postings through an external jobs API, and uses an LLM to generate an evidence-based market analysis.

The application follows an agentic workflow using LangGraph, with human-in-the-loop interaction and AI-powered tool selection.

## Key Features

- **Human-in-the-Loop:** Requests missing hiring information before proceeding.
- **AI Tool Selection:** Uses an LLM to decide when to invoke the job-search tool.
- **Real-Time Job Search:** Retrieves job postings through the Jobvetta API.
- **Market Analysis:** Evaluates hiring demand, required skills, salary availability, and hiring difficulty.
- **Evidence-Based Insights:** Grounds analysis in retrieved job postings and identifies data limitations.
- **Structured Reporting:** Generates a JSON report containing the hiring request, search results, market analysis, and errors.

## Technology Stack

- Python
- LangGraph
- LangChain
- Groq LLM
- Jobvetta Jobs API
- Pydantic
- Requests
- python-dotenv

## Workflow Architecture

1. **Input Collection:** Receives the target role, location, experience level, and hiring volume.
2. **Requirement Validation:** Checks whether all required hiring information is available.
3. **Human Clarification:** Uses LangGraph's interrupt and resume functionality to collect missing information.
4. **Agent Decision:** The LLM selects the job-search tool and determines its arguments.
5. **Job Retrieval:** Fetches relevant job postings using the external Jobs API.
6. **Market Analysis:** The LLM analyzes the retrieved postings and produces structured insights.
7. **Report Generation:** Saves the final market research results as a JSON file.

## Project Structure

```text
talent-market-scout/
│
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── graph.py
│   ├── nodes.py
│   ├── state.py
│   └── report.py
│
├── tools/
│   ├── __init__.py
│   └── jobs_api.py
│
├── prompts/
│   └── market_analysis.txt
│
├── requirements.txt
├── test_api.py
├── market_research_report.json
├── .gitignore
└── README.md
```

## Setup and Installation

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/talent-market-scout.git
cd talent-market-scout
```

### 2. Create a virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
JOBVETTA_API_KEY=your_jobvetta_api_key
```

Never commit API keys or the `.env` file to GitHub.

## Run the Application

```bash
python -m app.main
```

The agent starts by collecting the hiring request. If required information is missing, it asks the user for clarification before continuing with job retrieval and analysis.

## Output

The application generates:

`market_research_report.json`

The report contains:

- Hiring request details
- API-reported total matching jobs
- Number of job records fetched
- Agent tool-selection decision
- Retrieved job postings
- AI-generated market analysis
- Errors and limitations, if any

## Limitations

- The number of records fetched may be smaller than the total matches reported by the API.
- Salary information depends on whether job postings provide salary data.
- Job descriptions may be incomplete or duplicated.
- Market conclusions are based only on the retrieved sample and should not be treated as a complete representation of the hiring market.
- Availability and quality of results depend on the external Jobs API.

## Future Improvements

- Add support for multiple job-search sources.
- Improve duplicate detection and data normalization.
- Introduce advanced market analytics and visualizations.
- Add export options for PDF and Excel reports.
- Expand recruiter-facing customization.

## Author

**P Praneeth Yuvraj**

AI Enablement Engineer Fellowship Assessment Project
