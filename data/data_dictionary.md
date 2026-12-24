# Synthetic data dictionary

All identifiers are fictional. Amounts are USD; timestamps are UTC.

| Transaction field | Meaning |
|---|---|
| transaction_id | Unique payment identifier |
| customer_id | Synthetic customer identifier |
| account_id | Foreign key to customer_accounts.csv |
| timestamp_utc | ISO-8601 timestamp |
| account_segment | Consumer or commercial |
| channel | ACH, WIRE, DEBIT, CREDIT, ONLINE, OTHER |
| amount_usd | Positive payment amount |
| beneficiary_id | Synthetic recipient identifier |
| home_country | Account home country |
| country_code | Transaction country |
| device_id | Synthetic device identifier |
| transaction_status | Simulated payment status |

customer_accounts.csv: account_id, customer_id, account_segment, open_date, home_country, device_id.

fraud_labels.csv: transaction_id, simulated_fraud_label (0 or 1), scenario_type. Labels are separate from detection inputs and are simulated ground truth.

Run python src/generate_data.py and python src/validate_data.py from the repository root (Python 3.10+). Seed: 20261223. Generated CSV files are not committed.
