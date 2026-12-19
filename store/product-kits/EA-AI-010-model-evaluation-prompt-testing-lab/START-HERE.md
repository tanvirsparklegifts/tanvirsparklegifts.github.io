# EA-AI-010 — Model Evaluation & Prompt Testing Lab
**EA AI STUDIO · Model-agnostic evaluation toolkit · v1.0**

## Included
- Evaluation protocol and test-case schema.
- 25-case starter test set with expected behavior.
- Scoring rubric for correctness, grounding, safety and consistency.
- Run log and regression comparison worksheets.

## Workflow
Define task, intended users, model/version, prompt version and risk level. Run identical test cases across candidate configurations. Score outputs against the rubric with evidence. Review failures and regressions; do not rely on one aggregate score. Repeat after any prompt/model change.

## Limitations
This kit does not call model APIs or include model credits. Results are only valid for the recorded model, settings, date and test data. Human reviewers must assess high-impact or ambiguous cases.
