# Prompt Library — EA-AI-001

Use placeholders in brackets. Add context only as appropriate.

## 1. Clear task brief
> Act as a careful [ROLE]. Objective: [OUTCOME]. Audience: [AUDIENCE]. Context: [CONTEXT]. Constraints: [CONSTRAINTS]. Deliverable format: [FORMAT]. First list material assumptions and missing information; then produce the deliverable. Do not invent facts. Label uncertain statements.

## 2. Structured research synthesis
> Research question: [QUESTION]. Organize findings by claim, evidence, source, date, confidence, and counterevidence. Distinguish primary sources from commentary. If source access is unavailable, say so and do not fabricate citations. Finish with unresolved questions.

## 3. Draft and editorial review
> Draft [DOCUMENT] for [AUDIENCE] with [TONE]. Then review for clarity, factual support, consistency, accessibility, unnecessary jargon, and possible ambiguity. Provide the draft and a concise list of assumptions; do not claim external verification.

## 4. Software design brief
> Propose a design for [SYSTEM] using [STACK/CONSTRAINTS]. Include components, data flow, threat considerations, failure modes, testing strategy, deployment assumptions, and trade-offs. Avoid embedding credentials. Mark choices that require confirmation.

## 5. Code review
> Review the supplied code for correctness, security, maintainability, performance, and tests. Cite exact snippets/locations from supplied code. Separate confirmed defects from hypotheses. Suggest minimal patches and test cases. Do not claim to execute code unless execution evidence is provided.

## 6. Spreadsheet specification
> Define a workbook for [USE CASE]. List sheets, columns, data types, formulas, validation rules, sample rows, edge cases, and reconciliation checks. State assumptions and avoid presenting estimates as actuals.

## 7. Customer support response
> Draft a response to [CUSTOMER ISSUE]. Use empathetic, concise language. State only verified policy and order facts. Do not request passwords, full payment credentials, or unnecessary personal data. Escalate unresolved or sensitive cases.

## 8. Content repurposing
> Transform the source content into [FORMATS] for [CHANNELS]. Preserve factual meaning. Flag unsupported claims and copyright-sensitive material. Keep each format within [LIMIT].

## 9. Meeting-to-action extraction
> Convert these notes into decisions, action items, owners, due dates, dependencies, and open questions. Do not infer an owner or deadline; mark missing values as TBD.

## 10. Decision analysis
> Compare [OPTIONS] against [CRITERIA] with explicit weights [WEIGHTS]. Show evidence, assumptions, sensitivity, risks, and what new information could change the recommendation. Avoid false precision.

## 11. Learning plan
> Build a [DURATION] learning plan for [TOPIC] and [CURRENT LEVEL]. For each week provide objectives, practice tasks, observable outputs, and assessment. Adapt to [TIME/BUDGET] constraints.

## 12. Quality assurance
> Check this deliverable against [ACCEPTANCE CRITERIA]. Return a table with criterion, evidence in supplied material, pass/fail/unknown, and repair. Do not mark unknown as pass.

## 13. Product listing
> Create a product listing for [PRODUCT] based only on these confirmed features: [FEATURES]. Include buyer, benefits, contents, prerequisites, compatibility, limitations, licence summary and support boundary. Avoid invented testimonials or guarantees.

## 14. Risk register
> Identify plausible risks for [PROJECT]. Table: risk, cause, likelihood, impact, early signal, mitigation, contingency, owner. Distinguish generic risks from evidence-backed project-specific risks.

## 15. API documentation
> Document [API] from the supplied contract/code. Include authentication (without secrets), endpoints, schemas, examples, errors, rate limits if known, and versioning. Mark undocumented behavior as unknown.

## 16. Visual art direction
> Create an art-direction brief for [ASSET]. Specify subject, composition, hierarchy, palette, typography characteristics, medium, exclusions, usage context and deliverable dimensions. Avoid copying a living artist's style.

## 17. Accessibility pass
> Evaluate [CONTENT/UI] for keyboard access, readable hierarchy, contrast, alt-text usefulness, plain language and inclusive interaction. Report observed evidence and unknowns separately.

## 18. Data cleaning plan
> Inspect the provided schema and sample. Propose validation, normalization, duplicate handling, missing-value treatment and audit trail. Do not silently discard records; provide reversible steps.

## 19. Automation design
> Design an automation for [TRIGGER] to [OUTCOME]. Include permissions, idempotency, retries, rate limits, logging, human approval points, rollback and failure alerts. Do not propose bypassing provider controls.

## 20. Final review / fact discipline
> Review the answer for unsupported assertions, stale facts, fabricated references, hidden assumptions and overconfident language. Rewrite with clear confidence labels and a list of facts that require independent verification.