# AI Customer Support Knowledge Workflow
**SKU:** EA-AI-009 · EA AI STUDIO · v1.0

## Safe operating principles
Respond from the approved knowledge base only. If policy is absent or ambiguous, escalate. Never expose customer data, internal credentials, or private notes. Do not independently approve refunds, chargebacks, account access, or legal commitments.

## Intent taxonomy
- Product/how-to
- Order or delivery status
- Billing/payment question
- Account/access
- Refund/return request
- Complaint/urgent issue
- Privacy/security concern
- Unknown / needs human triage

## Support response prompt
Classify the customer message using the taxonomy. Cite the exact approved KB article/section used. Draft a concise empathetic response that answers only supported facts. If needed information is missing, ask one focused question. For policy exceptions, security concerns, payment disputes, or uncertain answers, recommend human escalation and provide a reason. Do not claim an action was completed unless the action result is supplied.

## Knowledge article template
Article ID · title · owner · status · last reviewed · scope · procedure · exceptions · escalation contact/role · source policy · revision history.

## QA sampling
Review a sample of responses for correctness, tone, citation, privacy, escalation, and false action claims. Record failure category, severity, corrective action, and reviewer.