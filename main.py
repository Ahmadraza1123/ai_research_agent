from dotenv import load_dotenv
load_dotenv()

from agents.planner_agent import plan_task
from agents.research_agent import research
from agents.summarizer_agent import summarize
from agents.writer_agent import write_report


def run_agent(topic):

    print("Planning tasks...")
    tasks = plan_task(topic)

    print("Researching...")
    research_data = research(tasks)

    print("Summarizing...")
    summary = summarize(research_data)

    print("Writing report...")
    report = write_report(topic, summary)

    return report

if __name__ == "__main__":

    topic = input("Enter research topic: ")

    final_report = run_agent(topic)

    print("\n Final Report\n")
    print(final_report)