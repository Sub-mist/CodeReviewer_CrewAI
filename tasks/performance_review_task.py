from crewai import Task

def performance_review_task(agent, file_path):
    with open(file_path, "r") as f:
        code_content = f.read()

    return Task(
        description=(
            "Analyze the following code for performance bottlenecks. "
            "Identify:\n"
            "- Inefficient loops\n"
            "- Redundant calculations\n"
            "- Poor choice of data structures\n"
            "- Excessive memory allocation\n"
            "- Opportunities for parallel processing\n\n"
            "Provide specific suggestions for improvement.\n\n"
            f"Code:\n{code_content}"
        ),
        expected_output=(
            "A detailed performance review with:\n"
            "1. Line-specific performance issues.\n"
            "2. Explanation of the problem.\n"
            "3. Suggested optimizations or alternatives."
        ),
        agent=agent
    )
