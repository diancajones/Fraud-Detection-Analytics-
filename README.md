# Fraud Detection, Investigation & Risk Intelligence System

**Independent professional portfolio project | Banking and financial services**

Author: Dianca Jones

## Professional experience alignment
This simulation is informed by my experience at Bank of America as a Sr. Fraud & Detection Analyst (November 2012–June 2016), including transaction review, ACH and wire payments, commercial banking, fraud investigations, anomaly analysis, risk registers, control monitoring and leadership reporting. It is not a Bank of America internal system, commissioned project or representation of actual bank policies. All records will be synthetic.

## Business objective
Develop a reproducible analytics workflow that identifies suspicious transactions, prioritizes alerts, supports investigator review and communicates risk exposure to leadership. Alerts are indicators for review, not proof of fraud.

## Planned capabilities
- Generate 50,000 synthetic financial transactions with 7,000 simulated fraud labels (14%) and 43,000 legitimate labels (86%).
- Analyze ACH, wire and other banking activity using MySQL; Python is used only for synthetic data preparation and import.
- Detect unusual transaction patterns, possible duplicates and account activity anomalies.
- Assign explainable risk scores and prioritize alerts for human review.
- Document simulated investigations, control gaps and mitigation recommendations.
- Report fraud trends and potential exposure through dashboard-ready exports and Power BI.

## Project roadmap
| Phase | Deliverables | Status |
| --- | --- | --- |
| 1 | [Business requirements](docs/business-requirements.md), [technical design](docs/technical-design.md) | Complete |
| 2 | [Generator](src/generate_data.py), [validator](src/validate_data.py), [data dictionary](data/data_dictionary.md), [data quality documentation](docs/data-quality-report.md) | Published; reproducible locally |
| 3 | MySQL analytics, SQL detection engine and tests | Schema and reconciliation published; execution pending |
| 4 | Risk register, investigation case and executive findings | Planned |
| 5 | Dashboard, demonstration and interview preparation | Planned |

## Reproduce the dataset

Run `python src/generate_data.py` and `python src/validate_data.py` from the repository root with Python 3.10+. Generated CSV files and the validation JSON are produced locally rather than committed. The 14% fraud rate is an intentionally enriched simulation assumption, not an actual employer fraud rate.

## Responsible use
No real customer, employee, account or employer data. This is an educational simulation; results do not establish real-world detection effectiveness or regulatory compliance. No live payment blocking or customer decisions.

[Return to professional portfolio](https://github.com/diancajones)
