from crewai import Task

def report_generation_task(agent, findings):
    return Task(
        description=(
            "Combine the following findings from multiple code reviewers into a single structured report. "
            "Use Markdown formatting with sections for each type of review.\n\n"
            f"{findings}"
        ),
        expected_output=(
            "A final Markdown report containing:\n"
            "1. Syntax & Code Quality Review section.\n"
            "2. Security Audit section.\n"
            "3. Performance Review section.\n"
            "4. Documentation Review section.\n"
            "5. Conclusion and recommendations."
        ),
        agent=agent
    )
