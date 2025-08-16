from crewai import Crew

from agents.code_analyzer import code_analyzer_agent
from agents.security_auditor import security_auditor_agent
from agents.performance_reviewer import performance_reviewer_agent
from agents.documentation_reviewer import documentation_reviewer_agent
from agents.report_generator import report_generator_agent

from tasks.analyze_code_task import analyze_code_task
from tasks.security_audit_task import security_audit_task
from tasks.performance_review_task import performance_review_task
from tasks.documentation_review_task import documentation_review_task
from tasks.report_generation_task import report_generation_task

if __name__ == "__main__":
    test_file = "samples/test1.py"
    
    # Agents
    code_analyzer = code_analyzer_agent()
    security_auditor = security_auditor_agent()
    performance_reviewer = performance_reviewer_agent()
    documentation_reviewer = documentation_reviewer_agent()
    report_generator = report_generator_agent()

    # Tasks
    analyze_task = analyze_code_task(code_analyzer, test_file)
    security_task = security_audit_task(security_auditor, test_file)
    performance_task = performance_review_task(performance_reviewer, test_file)
    documentation_task = documentation_review_task(documentation_reviewer, test_file)

    # Crew for reviews
    review_crew = Crew(
        agents=[code_analyzer, security_auditor, performance_reviewer, documentation_reviewer],
        tasks=[analyze_task, security_task, performance_task, documentation_task],
        verbose=True
    )
    findings = review_crew.kickoff()

    # Final report
    report_task = report_generation_task(report_generator, findings)
    final_crew = Crew(
        agents=[report_generator],
        tasks=[report_task],
        verbose=True
    )
    report = final_crew.kickoff()

    # Saving
    with open("final_report.md", "w", encoding="utf-8") as f:
        f.write(report.raw)

    print("\n✅ Final report saved to final_report.md")
