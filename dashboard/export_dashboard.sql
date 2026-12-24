-- MySQL 8; reporting only, after evaluation labels have been imported.
USE fraud_portfolio;
-- Export this result as dashboard_data.csv in MySQL Workbench.
-- Labels are simulation ground truth, never inputs to fraud detection.
SELECT DATE_FORMAT(t.timestamp_utc,'%Y-%m') AS month,
 t.channel,t.account_segment AS segment,l.scenario_type,l.simulated_fraud_label,
 COUNT(*) AS transactions,SUM(t.amount_usd) AS amount_usd
FROM transactions t JOIN evaluation_labels l USING(transaction_id)
GROUP BY DATE_FORMAT(t.timestamp_utc,'%Y-%m'),t.channel,t.account_segment,l.scenario_type,l.simulated_fraud_label
ORDER BY month,channel,segment,scenario_type;
