# Python Developer Prompt Library

## 1. Requirements decomposition
Translate the supplied brief into scope, non-goals, user stories, acceptance criteria, API/data contracts, security concerns, edge cases and phased implementation. Maintain a traceability table. Mark ambiguity; do not invent requirements.

## 2. Architecture review
Evaluate the supplied architecture against scale, reliability, security, maintainability and operational complexity. Cite the exact evidence supplied. Offer a minimal viable design and identify decisions requiring owner approval.

## 3. FastAPI endpoint scaffold
Generate a route using only the approved schema and behavior. Include Pydantic validation, dependency injection where justified, explicit status/error semantics and docstrings. Provide tests separately. Do not invent auth policy.

## 4. Structured diff review
Review only the provided diff. For each finding include severity, file/line evidence, impact, reproduction or reasoning, confidence and minimal fix. Separate blocking defects from suggestions. Say “no finding” when evidence is insufficient.

## 5. Pytest test design
Derive tests from acceptance criteria: success, invalid input, boundary values, authorization, dependency outage, concurrency and regression. Mock external systems. Label tests as proposed until actually run.

## 6. Security and privacy review
Check input validation, authorization boundaries, injection, secrets, sensitive logging, data minimization, dependency risk and unsafe defaults. Distinguish observed defect from unverified risk.

## 7. Refactor plan
Propose one bounded refactor. Preserve behavior. Show affected modules, migration risk, tests, rollback path and measurable acceptance criteria.

## 8. Dependency review
Inspect the supplied manifests/lockfiles. Identify direct/transitive dependencies, pinning and license questions. Do not claim a CVE or license conclusion without current authoritative evidence.

## 9. OpenAPI documentation
Document only confirmed routes, schemas, auth requirements, status codes and examples. Use synthetic data and explicit error examples.

## 10. Release review
Create a release checklist covering tests, migrations, secrets, observability, rollback, dependency inventory, documentation and owner sign-off.

## Universal guardrail
Do not claim code was executed, tests passed, vulnerabilities were confirmed, or a deployment succeeded unless the corresponding evidence is supplied.
