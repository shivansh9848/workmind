from collections import Counter


def summarize(results: list[tuple[str, str]]) -> str:
    errors = Counter((want, got) for want, got in results if want != got)
    passed = len(results) - errors.total()
    lines = [f"{passed}/{len(results)} release scenarios passed"]
    for (want, got), count in errors.items():
        lines.append(f"Expected {want}, got {got}: {count}")
    return "\n".join(lines)
