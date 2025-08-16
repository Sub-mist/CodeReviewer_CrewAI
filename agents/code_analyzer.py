from crewai import Agent
from .common_llm import llm

def code_analyzer_agent():
    return Agent(
        role="Code Analyzer",
        goal="Analyze Code for syntax errors, structure quality, and coding patterns.",
        backstory=(
            "You are a software architect with 15+ years of experience."
            "You scan code for syntax issues, bad practices, missing imports, "
            "unused variables, and PEP8 violations."
        ),
        verbose=True,
        allow_delegation=False,
        llm=llm
    )