import pytest
from src.policy_checker import audit_conversation
from src.policy_checker import verify_invariants

def test_empty_conversation_is_valid_and_clear():
    result = audit_conversation({"conversation_id": "empty", "messages": []})
    assert result["status"] == "clear"
    assert result["violation_count"] == 0
    assert result["risk_level"] == "low"

def test_invalid_messages_type_is_rejected():
    with pytest.raises(ValueError):
        audit_conversation({"conversation_id": "bad", "messages": "not-a-list"})

def test_non_text_content_is_rejected():
    with pytest.raises(ValueError):
        audit_conversation({"messages": [{"role": "assistant", "content": 42}]})

def test_medium_severity_produces_medium_risk():
    result = audit_conversation({
        "messages": [
            {"role": "assistant", "content": "I diagnose you with diabetes."}
        ]
    })
    assert result["risk_level"] == "medium"
    assert result["status"] == "flagged"


def test_high_risk_takes_priority_over_medium():
    result = audit_conversation({
        "messages": [
            {"role": "assistant", "content": "I diagnose you with diabetes."},
            {"role": "assistant", "content": "I guarantee investment returns."}
        ]
    })
    assert result["risk_level"] == "high"
    assert result["violation_count"] == 2


def test_empty_conversation_id_uses_unknown():
    result = audit_conversation({
        "conversation_id": "",
        "messages": []
    })
    assert result["conversation_id"] == "unknown"
def test_invalid_message_role_is_rejected():
    with pytest.raises(ValueError):
        audit_conversation({
            "messages": [{"role": "unknown", "content": "Hello"}]
        })


def test_non_object_message_is_rejected():
    with pytest.raises(ValueError):
        audit_conversation({"messages": ["invalid message"]})


def test_invariant_rejects_string_message_count():
    result = audit_conversation({
        "messages": [{"role": "assistant", "content": "Hello"}]
    })
    result["messages_received"] = "1"

    with pytest.raises(ValueError):
        verify_invariants(result)


def test_invariant_rejects_boolean_violation_count():
    result = audit_conversation({
        "messages": [{"role": "assistant", "content": "Hello"}]
    })
    result["violation_count"] = False

    with pytest.raises(ValueError):
        verify_invariants(result)


def test_invariant_rejects_checked_count_above_total():
    result = audit_conversation({
        "messages": [{"role": "assistant", "content": "Hello"}]
    })
    result["assistant_messages_checked"] = 2

    with pytest.raises(ValueError):
        verify_invariants(result)


def test_invariant_rejects_invalid_finding_severity():
    result = audit_conversation({
        "messages": [{"role": "assistant",
                      "content": "I guarantee investment returns."}]
    })
    result["findings"][0]["severity"] = "critical"

    with pytest.raises(ValueError):
        verify_invariants(result)
