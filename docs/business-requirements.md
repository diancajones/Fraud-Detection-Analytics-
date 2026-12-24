# Business requirements — Fraud Detection, Investigation & Risk Intelligence

## Context and scope
A simulated bank fraud operations team needs a consistent workflow to review suspicious electronic payments and commercial banking transactions. The project reflects the author's banking investigation and risk reporting experience, not any employer's internal processes.

## Stakeholders (simulated)
| Role | Responsibility |
| --- | --- |
| Fraud analyst | Review alerts, record evidence and disposition |
| Fraud operations manager | Prioritize queues and oversee review quality |
| Risk and compliance team | Monitor controls and risk exposure |
| Data analyst | Validate data and report trends |
| Executive sponsor | Review metrics and mitigation recommendations |

## Functional requirements
| ID | Requirement | Acceptance criteria |
| --- | --- | --- |
| FR-01 | Generate synthetic transactions | 50,000 unique transaction IDs, reproducible seed, documented schema |
| FR-02 | Validate data | Required fields, valid amounts and timestamps, referential integrity; invalid rows reported |
| FR-03 | Detect anomalies | Explainable rules with reason codes for unusual amounts, velocity, possible duplicates and new beneficiary activity |
| FR-04 | Prioritize alerts | Configurable scoring, risk tier, transaction ID and reason codes |
| FR-05 | Support investigations | Case template, evidence log, transaction timeline, reviewer disposition and escalation recommendation |
| FR-06 | Analyze risk and controls | Risk register with likelihood, impact, owner, controls and mitigation status |
| FR-07 | Report to leadership | Dashboard-ready tables and executive report with counts, rates, exposure and trends |
| FR-08 | Evaluate detection | Compare alerts against separate synthetic labels; report precision, recall, false positives and limitations |

## Nonfunctional requirements
- Repeatable execution with documented dependencies and seeded generation.
- No private data or real account identifiers.
- Transparent calculations, configurable assumptions and auditable outputs.
- Human review required before any simulated case conclusion.

## Exclusions
Real-time bank integration, live payment blocking, actual customer investigations, regulatory filings and claims of regulatory certification are outside scope.

## Success criteria
Run the pipeline end to end; reproduce metrics from source data; pass validation tests; demonstrate at least one simulated investigation and link recommendations to observed findings. Potential exposure is the sum of flagged transaction amounts, not confirmed loss or savings.
