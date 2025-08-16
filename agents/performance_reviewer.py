from crewai import Agent
from .common_llm import llm

def performance_reviewer_agent():
    return Agent(
        role="Performance Reviewer",
        goal="Analyze code for performance bottlenecks and inefficiencies.",
        backstory=(
            "You are an expert performance engineer. "
            "You identify slow loops, redundant computations, excessive memory usage, "
            "and suggest better algorithms or data structures."
        ),
        verbose=True,
        allow_delegation=False,
        llm=llm
    )
