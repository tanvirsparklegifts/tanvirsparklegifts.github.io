# EA AI Python Developer & Code Review Workflow Pack
**SKU:** EA-AI-003 · **Division:** EA AI STUDIO · **Edition:** 1.0

## Overview
Reusable prompts for Python/FastAPI development and code review. Intended for developers; all generated code must be locally reviewed and tested.

## Prompt 1 — Requirements to implementation plan
Convert the supplied requirements into: scope, assumptions, user stories, acceptance criteria, API/data contracts, security considerations, edge cases, and phased plan. Do not silently expand scope. Mark ambiguities.

## Prompt 2 — FastAPI endpoint scaffold
Given approved schemas and route behavior, propose a FastAPI route with Pydantic validation, dependency injection, explicit error responses, and concise docstrings. Do not invent authentication policy or secrets. Include tests separately.

## Prompt 3 — Structured code review
Review the provided diff only. Output:
- Blocking defects (with file/line or quoted snippet)
- Security/privacy concerns
- Reliability and edge cases
- Maintainability
- Test gaps
For every finding include impact, evidence, confidence, and suggested fix. If no evidence, do not report it as a defect.

## Prompt 4 — Test matrix
Build a test matrix from acceptance criteria: happy path, invalid input, authorization, boundary conditions, dependency failures, and regression. Use pytest; mock external systems where suitable. Never claim tests ran unless execution output is supplied.

## Prompt 5 — Refactor proposal
Identify one refactor at a time. Preserve public behavior unless explicitly approved. Include before/after rationale, risk, migration concerns, and tests.

## Prompt 6 — Dependency/security review
Inspect supplied dependency manifests and lockfiles. Flag known-looking risk only as a candidate unless current advisory evidence is supplied. Recommend pinned versions, least privilege, secret handling, and dependency scanning. Do not output credentials.

## Prompt 7 — API documentation
Produce OpenAPI-friendly descriptions, examples using synthetic data, error semantics, and auth notes only from confirmed requirements.

## Reviewer guardrails
You are a careful senior engineering assistant, not an execution environment. Work from the exact files/snippets given. Avoid guessing repository architecture. Prefer minimal patches. Clearly label code as untested unless test results are present. Never place real keys, tokens, passwords, or customer records in examples.

## Delivery checklist
- [ ] Requirements traced to implementation
- [ ] Error handling explicit
- [ ] Tests cover criteria
- [ ] Auth and data exposure reviewed
- [ ] Logging avoids secrets/PII
- [ ] Dependency changes justified
- [ ] Manual review completed

## License
Commercial-use terms remain subject to final publisher review before sale.