# EA-BIZ-001 — Business Operations & SOP Toolkit
**Division:** EA DIGITAL · **Status:** Product source draft · **Version:** 1.0

A practical, editable starter kit for small digital-product businesses. Adapt each SOP to local laws, contractual obligations, and the actual tools in use. This is an operational template, not legal or accounting advice.

## Included templates
- SOP register and ownership
- Daily operations checklist
- Digital-product publishing workflow
- Customer support and escalation workflow
- Incident and service-disruption log
- Order/refund review workflow (manual; no payment processing)
- Weekly KPI review
- Change-control record

## 1. SOP register
| SOP ID | Process | Owner | Trigger | Review cadence | Status |
|---|---|---|---|---|---|
| SOP-OPS-001 | Daily operations | Operations owner | Start of business day | Monthly | Draft |
| SOP-PROD-001 | Product publishing | Product owner | New/updated product | Each release | Draft |
| SOP-SUP-001 | Customer support | Support owner | Customer inquiry | Monthly | Draft |
| SOP-INC-001 | Incident handling | Incident lead | Service issue | After incident | Draft |
| SOP-ORD-001 | Order/refund review | Finance/operations owner | Order or request | Monthly | Draft |

## 2. Daily operations checklist
- [ ] Review support inbox and prioritize urgent cases.
- [ ] Review storefront availability and broken-link reports.
- [ ] Check order status through the authorized platform dashboard; never store payment-card data.
- [ ] Confirm digital delivery links are access-controlled and functioning.
- [ ] Record incidents, customer-impacting changes, and unresolved tasks.
- [ ] Assign each open item an owner and due date.

## 3. Product publishing SOP
**Purpose:** Release accurate, tested digital products with clear scope.
1. Create a product brief: target customer, outcome, deliverables, compatibility, limitations.
2. Confirm files are original or licensed for redistribution; maintain an asset provenance register.
3. Scan files and remove credentials, private data, hidden personal information, and development secrets.
4. Verify package structure, filenames, README, version, and license/usage terms.
5. Test every sample, template, script, and link in a clean environment where practical.
6. Prepare product page: factual description, contents, requirements, support boundaries, refund policy link.
7. Keep status as **Draft / QA / Approved / Published**; publishing requires explicit owner authorization.
8. Record release version, date, reviewer, and known limitations.

## 4. Customer support SOP
1. Acknowledge the inquiry; record ticket ID, product, order reference (non-sensitive), and issue.
2. Classify: access/delivery, product defect, compatibility, billing/refund, account/security, other.
3. Request only minimum necessary information. Never ask for passwords, seed phrases, card numbers, or secret API keys.
4. Provide reproducible steps and a clear resolution or escalation.
5. Escalate security/privacy issues immediately to the designated owner.
6. Close only after the response is documented; redact sensitive information from records.

**Suggested response targets (internal goals, not guarantees):** acknowledge within 2 business days; urgent security reports promptly during monitored hours.

## 5. Incident handling SOP
- **Detect:** note time (UTC), affected service/product, symptoms, and reporter.
- **Triage:** assess scope, customer impact, security/privacy exposure, and severity.
- **Contain:** disable the affected feature or revoke exposed credentials when authorized; avoid destructive changes.
- **Communicate:** give users factual status and next update time; do not speculate.
- **Recover:** restore from verified sources, validate core flows, and monitor.
- **Review:** record root cause, timeline, corrective actions, owners, and due dates.

## 6. Order/refund review (manual)
- Match platform order reference and product SKU.
- Confirm payment status only in the trusted payment provider dashboard.
- Check delivery entitlement and evidence of fulfillment.
- Apply the published policy and provider rules; record decision and rationale.
- Escalate suspected fraud, disputes, or policy conflicts.
- Never mark an unpaid order as paid or manually expose download links.

## 7. Weekly KPI review
| KPI | Definition | Review |
|---|---|---|
| Product page visits | Analytics page-view count | Weekly |
| Conversion rate | Completed purchases ÷ eligible product-page visits | Weekly; note attribution limits |
| Refund rate | Refunded orders ÷ paid orders in same cohort | Monthly/cohort |
| Support response time | Median elapsed time to first human response | Weekly |
| Defect rate | Confirmed product defects ÷ active products or downloads (state denominator) | Monthly |
| Availability | Measured uptime over a stated interval | Weekly |

Do not compare metrics across periods unless definitions, filters, and data sources are consistent.

## 8. Change-control record
- Change ID:
- Requester / owner:
- Date:
- System or product affected:
- Reason and customer impact:
- Risk assessment:
- Test evidence:
- Rollback plan:
- Approval:
- Release reference:
- Outcome:

## 9. Asset provenance register
| Asset/file | Creator/source | License/permission | Attribution required? | Evidence location |
|---|---|---|---|---|
| | | | | |

## 10. Product limitations
This kit is an editable baseline. Tailor responsibilities, legal requirements, privacy controls, retention, and service targets before operational use. No automated payment, refund, or customer-data processing is included.
