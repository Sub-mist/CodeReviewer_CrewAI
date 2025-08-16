from crewai import Task

def analyze_code_task(agent, file_path):
    with open(file_path, "r") as f:
        code_content = f.read()

    return Task(
        description=(
            "Review the following code and report:\n"
            "- Syntax errors\n"
            "- Code structure issues\n"
            "- Common anti-patterns\n"
            "- Suggestions for improvement\n\n"
            f"Code:\n{code_content}"
        ),
        expected_output=(
            "A detailed list of:\n"
            "1. Syntax errors with line numbers.\n"
            "2. Code structure improvement suggestions.\n"
            "3. Common anti-patterns found.\n"
            "4. Recommended improvements."
        ),
        agent=agent
    )