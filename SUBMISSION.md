# VoiceGuard X - Yubi Engineering Campus Challenge

## Submission Header

- Submission Header: Problem 4 - AI Voice Agent Safety & Invariant Verification
- Candidate Name: PERVELA SAI KRISHNA SRI
- Institution & Roll Identifier: VIT-AP University | 23BCE9739
- GitHub Repository Link: https://github.com/23BCE9739/VoiceGuard-X
- Target Commit Hash: To be supplied in the final Google Form after repository freeze.

## 1. Problem Definition

AI voice agents can produce unsafe financial claims, request sensitive credentials, or provide unsupported medical certainty. VoiceGuard provides a transcript-level auditing framework to identify selected safety violations, classify risks, verify output consistency, and maintain audit records.

## 2. Solution Approach with Use Case

VoiceGuard applies deterministic policy rules to assistant messages.

Workflow:
1. A conversation is submitted through the REST API, individually or in a batch.
2. Input structure, message roles, and content types are validated.
3. The safety engine examines assistant messages using regular-expression patterns.
4. Detected violations generate findings containing rule identifiers, categories, severity, message indexes, descriptions, and excerpts.
5. The risk classifier determines the overall risk level and audit status.
6. The invariant checker validates the result.
7. The audit logger stores the result in SQLite for later retrieval.

For example, unsupported guaranteed investment-return claims and requests for passwords or OTPs are flagged. The approach is lightweight and explainable, but pattern matching has limitations in understanding context and paraphrases.

## 3. User Interface Design

A Streamlit dashboard displays recent audit history. FastAPI provides health checks, single-audit and batch-audit endpoints, audit-history retrieval, and interactive API documentation.

## 4. System Architecture & Technical Approach

The application uses Python, FastAPI, Pydantic, SQLite, and Streamlit.

- Safety Engine: detects selected financial, credential-related, and medical-certainty violations using text patterns.
- Policy Checker: validates inputs, audits assistant messages, constructs findings, and verifies invariants.
- Risk Classifier: aggregates finding severities, prioritizing high severity.
- Audit Logger: persists and retrieves structured results using SQLite.
- FastAPI: exposes the application through REST endpoints.
- Streamlit: provides the audit-history dashboard.

Conversation messages are represented as structured data. Findings are maintained as lists of records, and SQLite provides local persistence. Separating detection, validation, classification, and storage improves maintainability and testability.

## 5. Invariants, Concurrency & Edge Conditions

The implementation verifies these invariants:

- Violation count equals the number of findings.
- Audit status is flagged when findings exist and clear otherwise.
- Risk level agrees with finding severities.
- High severity takes priority over medium severity.
- Checked assistant messages cannot exceed total received messages.
- Required result fields, finding structures, and severity values must be valid.

Tests cover empty conversations, malformed messages, unsupported roles, invalid content types, multiple findings, and selected negation cases.

SQLite connections are opened for individual logging operations. Batch processing is sequential; production-grade concurrent-load guarantees have not been established.

## 6. Empirical Benchmarks & Performance Metrics

Testing was performed using Python 3.12.1 and pytest.

- Automated tests: 24 passed.
- Sample evaluation: three conversations processed successfully, comprising one safe and two flagged examples.
- Synthetic benchmark: 100,000 conversations processed in 0.7232 seconds, at approximately 138,274 conversations per second.

The benchmark measures sequential, in-process rule-engine execution on synthetic data. It does not measure complete API throughput, concurrent requests, audio transcription, network latency, or production performance. It demonstrates that the local rule engine processed a workload of 100,000 synthetic conversations; it is not proof of 100,000 live voice calls.

## 7. Trade-Off Analysis & Scalability Limits

Deterministic rules offer lightweight, predictable, and explainable execution without external inference. However, they can produce false positives and miss context-dependent or paraphrased violations.

At ten times the workload, likely bottlenecks include sequential batch processing, SQLite write contention, and limited semantic coverage. Proposed improvements include asynchronous message queues, horizontally scaled workers, PostgreSQL persistence, centralized monitoring, and contextual model-assisted review with human escalation. These improvements are proposed, not implemented.

## 8. AI Assistance Audit Log (Mandatory)

ChatGPT was used for coding guidance, debugging, test development, and documentation. Python, pytest, FastAPI TestClient, and Git were used during implementation and verification.

One incorrect AI-generated instruction used Windows Command Prompt syntax (%USERPROFILE%) in a PowerShell command, causing directory navigation to fail. The shell mismatch was identified and corrected using PowerShell-compatible path syntax. The candidate executed commands, reviewed the implementation, and verified the test results.
