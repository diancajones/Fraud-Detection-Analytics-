# Technical design

## Architecture
Synthetic generator → validation → SQLite database → SQL analysis and Python rules → alert queue → investigation and risk reporting → dashboard-ready CSV exports / Power BI.

## Planned repository structure
```
data/          # synthetic input and dictionary
src/           # generator, validation and scoring
sql/           # schema and analytical queries
tests/         # reproducibility and rule tests
outputs/       # generated alerts and aggregated metrics
docs/          # requirements, case study, risk register, executive summary
dashboard/     # dashboard specification and measures
```

## Data model
Transactions: transaction_id, account_id, timestamp_utc, channel, amount_usd, beneficiary_id, account_segment, country_code, device_id.
Accounts: account_id, account_segment, open_date.
Synthetic labels: transaction_id, simulated_fraud_label, scenario_type. Labels are held separately and excluded from scoring inputs.
Alerts: transaction_id, risk_score, risk_tier, reason_codes.
Cases: case_id, alert_id, reviewer_status, evidence_summary, disposition.

## Detection approach
Use configurable, documented heuristic rules for amount anomalies relative to historical activity, transaction velocity, possible duplicates and new beneficiaries. Compute historical features from prior activity only. Cap combined scores at 100 and document thresholds as simulation assumptions. Use separate labeled synthetic examples for evaluation, not as rule inputs. Investigators review alerts; a flag does not establish wrongdoing.

## Validation and metrics
- Check uniqueness, missing values, valid amounts and account references.
- Test rule boundaries, deterministic generation, and prevention of future-data leakage.
- Report alert rate, precision, recall, false-positive counts and flagged dollar exposure.
- Evaluate performance on a chronological holdout; synthetic labels do not establish production accuracy.
- Dashboard filters: time, payment channel, risk tier and account segment.

## Tools
Python, pandas, SQLite/SQL, GitHub, Power BI Desktop (optional visualization). A reproducible CSV export workflow will support review without Power BI.

## Implementation status
Design only. Dataset, executable scripts, tests, results and dashboard will be implemented in subsequent phases.
