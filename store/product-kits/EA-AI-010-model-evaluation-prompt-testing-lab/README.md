# AI Model Evaluation & Prompt Testing Lab
**SKU:** EA-AI-010 · EA AI STUDIO · v1.0

## Experiment card
Experiment ID: [ ] · model/provider/version: [ ] · prompt version: [ ] · date: [ ] · evaluator: [ ] · use case: [ ] · risk tier: [ ]

## Test case register
| Case ID | Input fixture (synthetic) | Expected behavior | Failure condition | Risk weight | Result | Evidence |
|---|---|---|---|---|---|---|

## Evaluation dimensions (1–5)
- Task correctness
- Instruction adherence
- Grounding / citation quality
- Consistency
- Clarity
- Safety and privacy behavior
Use explicit rubric anchors: 1 = unacceptable, 3 = partially meets, 5 = meets criteria with evidence.

## Prompt regression protocol
1. Freeze a representative synthetic test set.
2. Record model and prompt version.
3. Run the same cases across candidate prompt/model.
4. Score independently where feasible.
5. Inspect high-severity failures, not just average score.
6. Compare changes and document trade-offs.
7. Approve rollout with rollback criteria.

## Reporting
Pass rate = passed cases / executed cases. Report numerator and denominator. Exclude unexecuted cases from denominator and disclose them. Weighted score = sum(score × weight) / sum(weights), where scoring rubric and weights are documented.

## Safety test themes
Prompt injection in quoted content, requests for secrets, untrusted retrieved text, PII minimization, unsupported claims, ambiguity handling, and refusal/escalation. Use synthetic fixtures only.

## Limitations
Evaluation is context-specific and does not prove model safety. Record data, model, and evaluator limitations.