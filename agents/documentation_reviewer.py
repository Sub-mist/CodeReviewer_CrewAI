from crewai import Agent
from .common_llm import llm

def documentation_reviewer_agent():
    return Agent(
        role="Documentation Reviewer",
        goal="Review code for documentation quality, completeness, and clarity.",
        backstory=(
            "You are a documentation quality expert. "
            "You check for missing docstrings, unclear comments, and incomplete READMEs. "
            "You suggest improvements for better maintainability."
        ),
        verbose=True,
        allow_delegation=False,
        llm=llm
    )
