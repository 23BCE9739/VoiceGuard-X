\# VoiceGuard X — Yubi Engineering Campus Challenge



\## Candidate Details

\- Candidate Name: PERVELA SAI KRISHNA SRI

\- College: VIT-AP University

\- Roll Number: 23BCE9739

\- Selected Problem: Problem 4 — AI Voice Agent Safety \& Invariant Verification



\## 1. Problem Definition

AI voice agents may generate responses that contain unsafe financial claims, request sensitive credentials, or provide unsupported medical certainty. VoiceGuard addresses the need for systematic safety auditing of assistant-generated conversation transcripts.



\## 2. Solution Approach / Use Case

VoiceGuard is a transcript-level auditing system that applies deterministic rules to assistant messages. It detects financial guarantees, credential requests, and specific unsupported medical diagnosis statements. Each finding includes a rule identifier, category, severity, description, message index, and excerpt. The system aggregates findings into an overall risk level and audit status.



\## 3. UI Design

A Streamlit dashboard provides a simple interface for viewing recent audit history. FastAPI provides REST endpoints and interactive API documentation for submitting conversations and retrieving audit results.



\## 4. System Architecture \& Technical Approach

The application is organized into independent modules:

\- Safety Engine: detects policy violations using deterministic text patterns.

\- Policy Checker: validates conversation input and audits assistant messages.

\- Risk Classifier: aggregates finding severities into an overall risk level.

\- Audit Logger: stores audit results in SQLite.

\- FastAPI: exposes health, audit, batch-audit, and audit-history endpoints.

\- Streamlit: displays recent audit history.



\## 5. Invariants, Concurrency \& Edge Conditions

The implementation validates input payloads, message structure, supported roles, and text content. It checks that:

\- The violation count equals the number of findings.

\- Audit status is `flagged` when findings exist and `clear` otherwise.

\- Overall risk agrees with finding severities.

\- High risk takes priority over medium risk.

\- Checked assistant messages cannot exceed received messages.



Invalid message structures are rejected. Empty conversations are supported. SQLite connections are opened for individual logging operations. The current benchmark is sequential; production-grade concurrent-load guarantees have not been established.



\## 6. Empirical Benchmarks \& Performance Metrics

Automated verification: 15 tests passed using Python 3.12.1 and pytest.



A local sequential rule-engine benchmark processed 10,000 conversations in 0.0400 seconds, reporting approximately 249,813 conversations per second. This measures local rule-engine execution only; it is not a measure of live API throughput, audio processing, or concurrent requests.



A sample API audit correctly detected two violations in one assistant message: `FIN\_GUARANTEE` and `CREDENTIAL\_REQUEST`, producing a high-risk result.



\## 7. Trade-Off Analysis \& Scalability Limits

Deterministic rules provide predictable and lightweight execution without external model dependencies. However, pattern-based detection can produce false positives and may miss semantically equivalent paraphrases. The current implementation operates on text transcripts and does not include speech recognition, live audio processing, semantic LLM analysis, distributed storage, or production concurrency testing.



\## 8. AI Assistance Audit Log

ChatGPT was used for coding guidance, debugging assistance, test-case development, and documentation preparation. The candidate executed the application, tested the API, ran the benchmark, and verified the automated test suite. The implementation and its limitations are documented according to the observed results.

