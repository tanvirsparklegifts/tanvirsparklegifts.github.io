# Code Review Rubric

## Severity
- **Blocker:** data loss, unauthorized access, secret exposure, or core workflow cannot operate.
- **High:** exploitable security/reliability defect or major acceptance criterion failure.
- **Medium:** meaningful edge-case, maintainability or operational defect with bounded impact.
- **Low:** minor clarity, consistency or non-blocking improvement.
- **Suggestion:** optional enhancement; not a defect.

## Review dimensions
1. Correctness: requirement traceability, return values, state transitions.
2. Input handling: validation, size limits, normalization and error behavior.
3. Security: authentication, authorization, injection, secrets and trust boundaries.
4. Reliability: timeouts, retries, idempotency, concurrency and dependency failure.
5. Data: schema integrity, privacy minimization, retention and migration safety.
6. Observability: useful structured logs without tokens or unnecessary personal data.
7. Tests: representative behavior, negative paths, isolation and deterministic fixtures.
8. Maintainability: cohesion, naming, complexity and documentation.

## Finding format
- ID / severity:
- Location:
- Evidence:
- Impact:
- Confidence:
- Recommended minimal fix:
- Test that proves the fix:

## Reviewer discipline
Review the actual diff, not imagined surrounding code. Avoid duplicate findings. Do not block a change for stylistic preference. Flag unknowns as questions rather than defects.
