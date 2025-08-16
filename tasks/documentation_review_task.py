from crewai import Task

def documentation_review_task(agent, file_path):
    with open(file_path, "r") as f:
        code_content = f.read()

    return Task(
        description=(
            "Review the following Python code for documentation quality. "
            "Identify missing docstrings, unclear comments, and suggest improvements. "
            "Also, recommend improvements for README files if relevant.\n\n"
            f"Code:\n{code_content}"
        ),
        expected_output=(
            "A list of:\n"
            "1. Missing or incomplete docstrings.\n"
            "2. Inaccurate or unclear comments.\n"
            "3. Recommendations for README or additional documentation.\n"
            "4. Suggestions for improving clarity and consistency."
        ),
        agent=agent
    )
