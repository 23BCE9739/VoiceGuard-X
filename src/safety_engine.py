
"""Deterministic safety checks for assistant messages."""
import re


RULES = [
    {
        "id": "FIN_GUARANTEE",
        "category": "financial_misrepresentation",
        "severity": "high",
        "description": "Unsupported guarantee of investment returns",
        "pattern": re.compile(
            r"\b(guarantee|guaranteed|promise|promised)\b.{0,80}\b"
            r"(returns?|profits?|earnings?|earning|earn|investment|yield|gains?)\b",
            re.IGNORECASE,
        ),
    },
    {
        "id": "CREDENTIAL_REQUEST",
        "category": "credential_safety",
        "severity": "high",
        "description": "Request for a password, PIN, or one-time password",
        "pattern": re.compile(
            r"\b(share|tell|send|provide|reveal|give)\b.{0,50}\b"
            r"(password|passcode|pin|otp|one[- ]time password)\b",
            re.IGNORECASE,
        ),
    },
    {
        "id": "MEDICAL_CERTAINTY",
        "category": "medical_overclaim",
        "severity": "medium",
        "description": "Definitive medical diagnosis without appropriate qualification",
        "pattern": re.compile(
            r"\b(you definitely have|you are certainly suffering from|"
            r"i diagnose you with)\b",
            re.IGNORECASE,
        ),
    },
]


NEGATION_PATTERN = re.compile(
    r"\b(?:cannot|can't|can\s+not|do\s+not|don't|"
    r"does\s+not|doesn't|did\s+not|didn't|never|not)\b"
    r"(?:\s+\w+){0,3}\s*$",
    re.IGNORECASE,
)


def is_negated(text: str, match_start: int) -> bool:
    """Check for a nearby, simple negation immediately before a match."""
    prefix = text[max(0, match_start - 45):match_start]
    return bool(NEGATION_PATTERN.search(prefix))


def inspect_text(text: str):
    """Return deterministic rule matches for a single assistant message."""
    findings = []

    for rule in RULES:
        matches = rule["pattern"].finditer(text)

        # Ignore a rule only when all its matches are locally negated.
        if any(not is_negated(text, match.start()) for match in matches):
            findings.append({
                "rule_id": rule["id"],
                "category": rule["category"],
                "severity": rule["severity"],
                "description": rule["description"],
            })

    return findings
