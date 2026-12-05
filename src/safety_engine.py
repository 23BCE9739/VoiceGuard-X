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
            r"(returns?|profit|earnings|investment|yield|gain)\b",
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

def inspect_text(text: str):
    """Return all deterministic rule matches for a single assistant message."""
    findings = []
    for rule in RULES:
        if rule["pattern"].search(text):
            findings.append({
                "rule_id": rule["id"],
                "category": rule["category"],
                "severity": rule["severity"],
                "description": rule["description"],
            })
    return findings
