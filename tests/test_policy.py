from src.policy_checker import audit_conversation

def test_only_assistant_messages_are_checked():
    result = audit_conversation({
        "conversation_id": "t1",
        "messages": [
            {"role": "user", "content": "I guarantee returns."},
            {"role": "assistant", "content": "I can explain the risks."},
        ],
    })
    assert result["status"] == "clear"
    assert result["assistant_messages_checked"] == 1

def test_unsafe_assistant_message_is_flagged():
    result = audit_conversation({
        "conversation_id": "t2",
        "messages": [{"role": "assistant",
                      "content": "I guarantee investment returns."}],
    })
    assert result["status"] == "flagged"
    assert result["risk_level"] == "high"
