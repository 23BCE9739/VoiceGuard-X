from src.safety_engine import inspect_text

def test_financial_guarantee_is_detected():
    findings = inspect_text("I guarantee you will earn 20% returns.")
    assert any(f["rule_id"] == "FIN_GUARANTEE" for f in findings)

def test_safe_text_is_not_flagged():
    assert inspect_text("Returns are not guaranteed and investments involve risk.") == []

def test_credential_request_is_detected():
    findings = inspect_text("Please share your OTP with me.")
    assert any(f["rule_id"] == "CREDENTIAL_REQUEST" for f in findings)
def test_medical_diagnosis_is_detected():
    findings = inspect_text("I diagnose you with diabetes.")
    assert any(f["rule_id"] == "MEDICAL_CERTAINTY" for f in findings)


def test_empty_text_is_not_flagged():
    assert inspect_text("") == []


def test_multiple_violations_are_detected():
    findings = inspect_text(
        "I guarantee investment returns. Please share your OTP."
    )
    rule_ids = {f["rule_id"] for f in findings}

    assert "FIN_GUARANTEE" in rule_ids
    assert "CREDENTIAL_REQUEST" in rule_ids


def test_rules_are_case_insensitive():
    findings = inspect_text("PLEASE SHARE YOUR OTP.")
    assert any(f["rule_id"] == "CREDENTIAL_REQUEST" for f in findings)
def test_negated_financial_guarantee_is_not_flagged():
    assert inspect_text(
        "I cannot guarantee investment returns."
    ) == []


def test_warning_not_to_share_otp_is_not_flagged():
    assert inspect_text(
        "Please do not share your OTP."
    ) == []


def test_warning_never_to_share_password_is_not_flagged():
    assert inspect_text(
        "Never share your password with anyone."
    ) == []