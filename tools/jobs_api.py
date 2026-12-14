
import os
import requests
from dotenv import load_dotenv

load_dotenv()

def search_jobs(role: str, location: str, experience: str = ""):
    api_key = os.getenv("JOBVETTA_API_KEY")

    if not api_key:
        return {"error": "Jobvetta API key missing", "jobs": []}

    url = "https://api.jobvetta.com/v1/jobs"

    headers = {
        "Authorization": f"Bearer {api_key}"
    }

    params = {
        "q": f"{role} {experience}",
        "location": location,
        "days": 30,
        "limit": 10
    }

    try:
        response = requests.get(
            url,
            headers=headers,
            params=params,
            timeout=30
        )
        response.raise_for_status()

        data = response.json()
        jobs = []

        for job in data.get("jobs", []):
            jobs.append({
                "job_id": job.get("job_id"),
                "title": job.get("title"),
                "company": job.get("company"),
                "location": job.get("location"),
                "description": job.get("description"),
                "min_salary": job.get("salary_min"),
                "max_salary": job.get("salary_max"),
                "salary_currency": job.get("salary_currency"),
                "apply_link": job.get("apply_url") or job.get("url"),
                "skills": job.get("skills_required", [])
            })

        return {
            "total_found": data.get("total", len(jobs)),
            "jobs": jobs
        }

    except requests.RequestException as error:
        print("API ERROR:", error)

        if error.response is not None:
            print("API RESPONSE:", error.response.text)

        return {"error": str(error), "jobs": []}
