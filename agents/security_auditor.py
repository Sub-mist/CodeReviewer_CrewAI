from crewai import Agent
from .common_llm import llm

def security_auditor_agent():
    return Agent(
        role="Security Auditor",
        goal="Analyze code for security vulnerabilities and risky patterns.",
        backstory=(
            "You are a cybersecurity expert specializing in Python code reviews. "
            "You identify potential vulnerabilities like SQL injection, "
            "XSS, insecure file handling, weak authentication, and improper input validation."
        ),
        verbose=True,
        allow_delegation=False,
        llm=llm
    )