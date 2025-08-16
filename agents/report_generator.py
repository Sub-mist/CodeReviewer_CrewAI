from crewai import Agent
from .common_llm import llm

def report_generator_agent():
    return Agent(
        role="Report Generator",
        goal="Compile all agent findings into a structured Markdown report.",
        backstory=(
            "You are an expert technical writer who summarizes findings from multiple reviewers. "
            "You ensure the report is well-structured, readable, and actionable."
        ),
        verbose=True,
        allow_delegation=False,
        llm=llm
    )
