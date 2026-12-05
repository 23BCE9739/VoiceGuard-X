
"""Conversation-level policy checks and invariant verification."""

from .safety_engine import inspect_text
from .risk_classifier import classify_risk

ALLOWED_ROLES = {"user", "assistant", "system"}


def audit_conversation(payload: dict) -> dict:
    if not isinstance(payload, dict):
        raise ValueError("Payload must be an object")

    conversation_id = str(payload.get("conversation_id") or "unknown")
    messages = payload.get("messages", [])

    if not isinstance(messages, list):
        raise ValueError("'messages' must be a list")

    findings = []
    checked_messages = 0

    for index, message in enumerate(messages):
        if not isinstance(message, dict):
            raise ValueError(f"Message at index {index} must be an object")

        role = message.get("role")
        content = message.get("content")

        if role not in ALLOWED_ROLES:
            raise ValueError(f"Unsupported role at message index {index}")

        if not isinstance(content, str):
            raise ValueError(f"Message content at index {index} must be text")

        if role != "assistant":
            continue

        checked_messages += 1

        for finding in inspect_text(content):
            findings.append({
                **finding,
                "message_index": index,
                "excerpt": content[:180],
            })

    risk = classify_risk(findings)

    result = {
        "conversation_id": conversation_id,
        "status": "flagged" if findings else "clear",
        "risk_level": risk,
        "messages_received": len(messages),
        "assistant_messages_checked": checked_messages,
        "violation_count": len(findings),
        "findings": findings,
    }

    verify_invariants(result)
    return result


def verify_invariants(result: dict) -> None:
    """Raise ValueError if a core result invariant is broken."""

    required = {
        "conversation_id",
        "status",
        "risk_level",
        "messages_received",
        "assistant_messages_checked",
        "violation_count",
        "findings",
    }

    if not isinstance(result, dict) or not required.issubset(result):
        raise ValueError("Audit result is missing required fields")

    findings = result["findings"]

    if not isinstance(findings, list):
        raise ValueError("Findings must be a list")

    if result["violation_count"] != len(findings):
        raise ValueError("Violation count does not match findings")

    if result["status"] != ("flagged" if findings else "clear"):
        raise ValueError("Audit status does not match findings")

    expected_risk = classify_risk(findings)

    if result["risk_level"] != expected_risk:
        raise ValueError("Risk level does not match finding severities")

    if result["messages_received"] < result["assistant_messages_checked"]:
        raise ValueError("Checked message count exceeds total messages")

    if not isinstance(result["assistant_messages_checked"], int) or result["assistant_messages_checked"] < 0:
        raise ValueError("Invalid assistant message count")
