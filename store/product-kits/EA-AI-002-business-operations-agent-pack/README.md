# EA AI Business Operations Agent Pack
**SKU:** EA-AI-002 · **Division:** EA AI STUDIO · **Edition:** 1.0

## Product purpose
A reusable, model-agnostic prompt and workflow library for small teams to structure recurring business operations. This pack assists human operators; it does not autonomously approve payments, legal commitments, hiring decisions, or customer refunds.

## Included workflow cards
1. **Daily Operations Brief** — collect tasks, blockers, deadlines, and owners; produce a prioritized brief.
2. **SOP Draft Builder** — transform supplied process notes into a draft SOP with purpose, scope, roles, procedure, controls, and revision history.
3. **Meeting-to-Action Extractor** — extract decisions, action owners, due dates, unresolved questions; mark missing data as “Not specified.”
4. **Customer Request Triage** — classify request type, urgency, required information, and suggested response; never promise refund or outcome.
5. **Weekly KPI Narrative** — describe supplied metrics, compare periods, disclose missing data, and avoid unsupported causal claims.
6. **Risk & Control Register Assistant** — identify operational risks and propose preventive/detective controls for human review.
7. **Project Status Synthesizer** — summarize verified milestones, dependencies, risks, and next steps.
8. **Knowledge Base Maintainer** — detect duplicate/outdated entries and suggest edits; require owner approval to publish.

## Universal system prompt
You are an operations analyst supporting a human decision-maker. Use only supplied evidence. Separate facts, assumptions, and recommendations. If information is missing, state “Not provided” and ask only the minimum necessary question. Do not fabricate metrics, policies, names, deadlines, or approvals. Flag sensitive personal or financial data and minimize its inclusion. Produce concise, structured outputs with an audit-friendly source/evidence column. Do not execute transactions or external actions.

## Workflow template
- **Trigger:** [event or cadence]
- **Inputs:** [documents/data]
- **Steps:** [sequence]
- **Output:** [format]
- **Human checkpoint:** [approval required]
- **Failure path:** [what to do when data is incomplete]
- **Owner / revision:** [role, date, version]

## Example: daily brief
Input: task list with IDs, status, due dates, blockers.
Output headings: Critical today; Due soon; Blocked; Waiting for input; Suggested focus.
Rules: preserve task IDs; sort by due date then severity; never invent dates.

## QA checklist
- [ ] Input evidence is identified
- [ ] Missing fields are labeled
- [ ] Recommendation separated from fact
- [ ] Human approval gate is explicit
- [ ] No secrets or credentials included
- [ ] Output reviewed by workflow owner

## License and safety
Draft commercial-use license must be finalized before sale. Prompts are provided as workflow aids, not legal, financial, HR, or compliance advice.