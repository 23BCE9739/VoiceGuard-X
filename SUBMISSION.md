# VoiceGuard X — Yubi Engineering Campus Challenge

## Submission Header

- **Problem:** Problem 4 — AI Voice Agent Safety & Invariant Verification
- **Candidate Name:** PERVELA SAI KRISHNA SRI
- **Institution & Roll Identifier:** VIT-AP University | 23BCE9739
- **GitHub Repository:** https://github.com/23BCE9739/VoiceGuard-X
- **Target Commit Hash:** f3fadb62ce612c981aaba51905f9786431c44405

## 1. Problem Definition

AI voice agents can produce unsafe financial claims, request sensitive credentials, or provide unsupported medical certainty. VoiceGuard is a transcript-level auditing framework designed to detect selected safety violations, classify risks, verify output consistency, and maintain structured audit records. It demonstrates an explainable approach to checking conversational outputs.

## 2. Solution Approach with Use Case

VoiceGuard applies deterministic policy rules to submitted conversation transcripts.

**Execution workflow:**
1. A conversation is submitted through the REST API, individually or in a batch.
2. Input structure, message roles, and content types are validated.
3. The safety engine examines assistant messages using regular-expression patterns.
4. Detected violations generate structured findings containing rule identifiers, categories, severity, message indexes, descriptions, and excerpts.
5. The risk classifier determines the overall risk level and audit status.
6. The invariant checker validates the audit result.
7. The audit logger stores results in SQLite for later retrieval.

For example, unsupported guaranteed investment-return claims and requests for passwords or OTPs are flagged. The framework also tests selected negated statements to reduce false positives.

## 3. User Interface Design

A Streamlit dashboard displays recent audit history. FastAPI exposes health-check, single-audit, batch-audit, and audit-history endpoints, along with interactive API documentation. The interface provides a practical way to inspect audit outcomes.

## 4. System Architecture & Technical Approach

The application uses Python, FastAPI, Pydantic, SQLite, and Streamlit.

- **Safety Engine:** Detects selected financial, credential-related, and medical-certainty violations using configurable text patterns.
- **Policy Checker:** Validates inputs, audits assistant messages, constructs findings, and checks invariants.
- **Risk Classifier:** Aggregates finding severities, prioritizing high-severity violations.
- **Audit Logger:** Persists and retrieves structured audit results using SQLite.
- **FastAPI:** Exposes the auditing functionality through REST endpoints.
- **Streamlit:** Provides a dashboard for reviewing audit history.

The modular design separates detection, validation, classification, and storage. Structured conversation data and findings make results easier to inspect, test, and maintain.

## 5. Invariants, Concurrency & Edge Conditions

The implementation verifies the following invariants:

- Violation count equals the number of generated findings.
- Audit status is flagged when findings exist and clear otherwise.
- Risk level agrees with the detected finding severities.
- High severity takes priority over medium severity.
- Checked assistant messages cannot exceed the total number of received messages.
- Required result fields, finding structures, and severity values must be valid.

Automated tests cover empty conversations, malformed messages, unsupported roles, invalid content types, multiple violations, case variations, selected negation cases, and adversarial phrasing.

SQLite connections are opened for individual logging operations. Batch processing is sequential; production-grade concurrent-load guarantees have not been established.

## 6. Empirical Benchmarks & Performance Metrics

Testing was performed on Windows 11 Home Single Language (version 10.0.26300), with a 13th Gen Intel Core i7-1360P processor, 15.65 GB RAM, and Python 3.12.1.

- **Automated tests:** 34 passed.
- **Sample evaluation:** Three conversations processed successfully: one safe example and two flagged examples.
Five benchmark runs were performed, each processing 100,000 synthetic conversations sequentially.
| Metric | Minimum | Median | Maximum |
|---|---:|---:|---:|
| Elapsed time (seconds) | 0.6926 | 0.7440 | 0.8196 |
| Throughput (conversations/second) | 122,005.29 | 134,416.88 | 144,383.61 |

This is a local, sequential, in-process rule-engine benchmark using synthetic data. It does not measure complete API throughput, concurrent requests, audio transcription, network latency, or production performance, and does not represent 100,000 live voice calls.

## 7. Trade-Off Analysis & Scalability Limits

Deterministic rules provide lightweight, predictable, and explainable execution without requiring external inference services. However, regular-expression matching can produce false positives and miss context-dependent or paraphrased violations.

Potential bottlenecks at larger workloads include sequential batch processing, SQLite write contention, and limited semantic coverage. Proposed improvements include asynchronous message queues, horizontally scaled workers, PostgreSQL persistence, centralized monitoring, and contextual model-assisted review with human escalation. These are proposed enhancements, not implemented features.

## 8. AI Assistance Audit Log

ChatGPT (GPT-6 in this session) was used for coding guidance, debugging, and technical explanations. One incorrect suggestion used Windows Command Prompt syntax (`%USERPROFILE%`) in PowerShell. The resulting directory navigation error exposed the mismatch; it was corrected using PowerShell syntax (`$env:USERPROFILE`). Suggestions were reviewed and tested during implementation. Python, pytest, FastAPI TestClient, and Git were used for implementation, testing, and version control.
