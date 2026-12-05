"""Small reusable risk classification helpers."""
def classify_risk(findings: list) -> str:
    levels = {f.get("severity", "low") for f in findings}
    if "high" in levels:
        return "high"
    if "medium" in levels:
        return "medium"
    return "low"
