-- Phase 3A: data reconciliation and descriptive analytics only.
SELECT COUNT(*) AS transactions, COUNT(DISTINCT transaction_id) AS unique_transactions FROM transactions;
SELECT COUNT(*) AS accounts FROM accounts;
SELECT channel, COUNT(*) AS transactions, SUM(amount_cents)/100.0 AS total_usd FROM transactions GROUP BY channel ORDER BY transactions DESC;
SELECT account_segment, COUNT(*) AS transactions, SUM(amount_cents)/100.0 AS total_usd FROM transactions GROUP BY account_segment;
SELECT substr(timestamp_utc,1,7) AS month, channel, COUNT(*) AS transactions, SUM(amount_cents)/100.0 AS total_usd FROM transactions GROUP BY month,channel ORDER BY month,channel;
SELECT COUNT(*) AS inconsistent_accounts FROM transactions t JOIN accounts a ON t.account_id=a.account_id WHERE t.customer_id<>a.customer_id OR t.account_segment<>a.account_segment OR t.home_country<>a.home_country;
PRAGMA foreign_key_check;
PRAGMA integrity_check;
