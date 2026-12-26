from workmind.agent.executor import Report


def render(report: Report) -> str:
    issue = report.issue
    state = "resolved" if issue.resolved else "open"
    scope = report.decision.scope if report.decision else "unverified"
    return "\n".join([
        f"{report.checklist.project} [Notion] - {report.verdict}",
        f"[Jira {issue.key}] {state}, assigned to {issue.owner}",
        f"[Gmail {issue.change}] Approval scope: {scope}",
    ])
