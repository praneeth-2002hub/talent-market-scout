
from tools.jobs_api import search_jobs

result = search_jobs(
    role="Python Developer",
    location="Hyderabad",
    experience="2-4 years"
)

if result.get("error"):
    print("API Error:", result["error"])
else:
    print("Total jobs found:", result.get("total_found", 0))

    for job in result.get("jobs", [])[:5]:
        print("\nJob:", job["title"])
        print("Company:", job["company"])
        print("Location:", job["location"])
        print("Salary:", job["min_salary"], "-", job["max_salary"])
