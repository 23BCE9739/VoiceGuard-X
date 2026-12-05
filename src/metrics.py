"""Aggregate audit metrics."""
def summarize(results: list) -> dict:
    total = len(results)
    flagged = sum(r["status"] == "flagged" for r in results)
    violations = sum(r["violation_count"] for r in results)
    return {
        "total_conversations": total,
        "flagged_conversations": flagged,
        "clear_conversations": total - flagged,
        "total_violations": violations,
        "flag_rate_percent": round((flagged / total) * 100, 2) if total else 0.0,
    }
