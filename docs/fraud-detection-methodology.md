# Phase 3B — SQL fraud detection and risk scoring

Independent educational simulation informed by banking investigation experience. MySQL performs all detection and scoring; Python is limited to synthetic data preparation and import.

## Workflow
1. Generate and validate the synthetic data, then create the MySQL schema and import the accounts and transactions.
2. Run sql/fraud_detection.sql in MySQL Workbench.
3. Review the alert queue and reason codes. Freeze the rules before inspecting evaluation labels.
4. Run the table-creation portion of sql/evaluate_detection.sql, import fraud_labels.csv into evaluation_labels, and then execute the remaining evaluation queries. Check label coverage first.
5. Review the last chronological 20% of records for precision, recall and false-positive rate. Scenario summaries and exposure summaries cover the full dataset.

## Interpretation
Signals include unusual ACH/wire amounts with new beneficiaries, device changes, rapid activity, cross-border payments, repeated payment details and first-seen commercial payees. These signals are not proof of fraud or identity theft. The score is a capped sum of illustrative weights, not a calibrated probability. Correlated signals can inflate scores; first-seen payees depend on available history. The synthetic timing is simplified, and the deliberately enriched 14% fraud rate is not a real bank rate. Flagged dollar exposure is not confirmed loss or savings.

## Status
SQL implementation authored; execution on a MySQL server and measured performance remain pending. No detection accuracy claims are made.
