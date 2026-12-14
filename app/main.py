
from langgraph.types import Command
from app.graph import app
import json 
from app.report import generate_report, save_report 

def run_scout():
    config = {"configurable": {"thread_id": "scout-demo-001"}}

    initial_request = {
        "role": "Python Developer",
        "location": "Hyderabad",
        "hiring_volume": 5
    }

    print("\nStarting Talent Market Scout Agent...")

    result = app.invoke(initial_request, config=config)

    if "__interrupt__" in result:
        print("\nAgent needs more information:")

        for item in result["__interrupt__"]:
            print(item.value)

        experience = input("\nEnter required experience: ")

        result = app.invoke(
            Command(resume={"experience": experience}),
            config=config
        )

    print("\n--- JOB MARKET RESULTS ---")
    print("API-reported total matches:", result.get("total_found", 0))
    print("Records fetched:", len(result.get("jobs", [])))

    print("\n--- AGENT TOOL DECISION ---")
    decision = result.get("agent_decision", {})

    if decision:
        print("Tool selected:", decision.get("tool_selected"))
        print("Arguments:", decision.get("tool_arguments"))
    else:
        print("No tool decision recorded.")

    print("\n--- ALL FETCHED JOB RECORDS ---")

    for index, job in enumerate(result.get("jobs", []), start=1):
        print(f"\nJOB {index}")
        print(json.dumps(job, indent=2, ensure_ascii=False, default=str))

    print("\n--- AI MARKET ANALYSIS ---")

    analysis = result.get("market_analysis", {})

    if analysis:
        for key, value in analysis.items():
            print(f"\n{key.replace('_', ' ').title()}:")

            if isinstance(value, list):
                for item in value:
                    print("-", item)
            else:
                print(value)
    else:
        print("Analysis not generated.")

    if result.get("errors"):
        print("\n--- ERRORS ---")
        for error in result["errors"]:
            print("-", error)

    print("\n--- GENERATING FINAL REPORT ---")

    report = generate_report(result)
    filename = save_report(report)

    print("Report generated successfully!")
    print("Saved as:", filename)
    print("\nAgent execution completed!") 

if __name__ == "__main__":
    run_scout()


   
