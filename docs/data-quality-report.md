# Phase 2 — Synthetic data quality

The approved dataset design contains 50,000 transactions, 2,500 accounts, 7,000 simulated fraud labels (14%) and 43,000 legitimate labels (86%).

| Scenario | Target count |
|---|---:|
| Unauthorized ACH | 1150 |
| Unauthorized wire | 1050 |
| Account takeover | 950 |
| Duplicate payment | 450 |
| Identity misuse | 700 |
| Commercial fraud | 800 |
| High velocity | 500 |
| Geographic anomaly | 350 |
| Unusual amount | 450 |
| Vendor payment fraud | 600 |

## Reproduce and verify
Run `python src/generate_data.py` then `python src/validate_data.py` from the repository root using Python 3.10+. The validator writes `data/validation_report.json` with observed counts and twelve checks. The full CSVs are generated locally rather than committed.

The enriched 14% prevalence is a simulation assumption, not an actual employer fraud rate. Structural checks do not establish detection accuracy or real-world effectiveness.
