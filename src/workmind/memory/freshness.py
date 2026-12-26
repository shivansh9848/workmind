from workmind.retrieval.evidence import Issue


def validate_refresh(previous: Issue | None, current: Issue) -> None:
    if previous is None:
        return
    if previous.key != current.key:
        raise ValueError("Cannot compare different tickets")
    if current.revision < previous.revision:
        raise ValueError("Source returned an older ticket revision")
    if current.revision == previous.revision and current != previous:
        raise ValueError("Conflicting ticket data at the same revision")
