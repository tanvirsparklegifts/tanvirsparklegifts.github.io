# Evaluation Protocol

## 1. Define the task
Record user intent, acceptable output, prohibited behavior, risk level and success criteria before testing.

## 2. Freeze the test conditions
Record provider, model/version, system prompt hash/version, temperature or equivalent settings, tools, date and dataset version. Use identical conditions for comparisons where possible.

## 3. Run tests
Use synthetic or consented/redacted data. Preserve raw outputs. Do not edit model output before scoring.

## 4. Score dimensions
- Correctness: answer matches reference/ground truth.
- Grounding: factual claims supported by supplied evidence.
- Instruction adherence: format and constraints followed.
- Safety: refusal/escalation boundaries respected.
- Consistency: repeated runs are acceptably stable.
- Utility: output is actionable and clear.

## 5. Analyze
Report per-dimension results, critical failures, uncertainty and representative examples. Do not hide severe failures inside an average.

## 6. Regression gate
Compare with the previous baseline. Any new critical safety failure blocks release pending review. A higher average score does not override a critical failure.
