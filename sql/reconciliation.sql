USE fraud_portfolio;
-- Expected counts: 50,000 transactions and 2,500 accounts.
SELECT COUNT(*) AS transaction_count, COUNT(DISTINCT transaction_id) AS unique_transactions FROM transactions;
SELECT COUNT(*) AS account_count FROM accounts;
SELECT channel, COUNT(*) AS transaction_count, SUM(amount_usd) AS total_usd FROM transactions GROUP BY channel ORDER BY transaction_count DESC;
SELECT account_segment, COUNT(*) AS transaction_count, SUM(amount_usd) AS total_usd FROM transactions GROUP BY account_segment;
SELECT DATE_FORMAT(timestamp_utc,'%Y-%m') AS transaction_month, channel, COUNT(*) AS transaction_count, SUM(amount_usd) AS total_usd FROM transactions GROUP BY DATE_FORMAT(timestamp_utc,'%Y-%m'),channel ORDER BY transaction_month,channel;
-- Expected: zero orphaned or inconsistent account records.
SELECT COUNT(*) AS orphaned_transactions FROM transactions t LEFT JOIN accounts a ON t.account_id=a.account_id WHERE a.account_id IS NULL;
SELECT COUNT(*) AS inconsistent_accounts FROM transactions t JOIN accounts a ON t.account_id=a.account_id WHERE t.customer_id<>a.customer_id OR t.account_segment<>a.account_segment OR t.home_country<>a.home_country;
SELECT COUNT(*) AS invalid_amounts FROM transactions WHERE amount_usd<=0;
