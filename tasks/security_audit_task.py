from crewai import Task

def security_audit_task(agent, file_path):
    with open(file_path, "r") as f:
        code_content = f.read()

    return Task(
        description=(
            "Perform a thorough security audit on the given code. "
            "Identify and explain vulnerabilities such as:\n"
            "- SQL Injection\n"
            "- Cross-Site Scripting (XSS)\n"
            "- Insecure deserialization\n"
            "- Use of hardcoded credentials\n"
            "- Lack of input validation\n"
            "- Insecure file operations\n"
            "- Use of outdated or vulnerable libraries\n\n"
            f"Code:\n{code_content}"
        ),
        expected_output=(
            "A list of identified security vulnerabilities with:\n"
            "1. Vulnerability type.\n"
            "2. Location in code.\n"
            "3. Explanation of risk.\n"
            "4. Suggested fix or mitigation strategy."
        ),
        agent=agent
    )