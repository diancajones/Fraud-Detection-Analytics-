-- MySQL 8.0+ | run AFTER scoring; labels used only for evaluation.
USE fraud_portfolio;
CREATE TABLE IF NOT EXISTS evaluation_labels (
 transaction_id VARCHAR(20) PRIMARY KEY,
 simulated_fraud_label TINYINT NOT NULL CHECK(simulated_fraud_label IN (0,1)),
 scenario_type VARCHAR(50) NOT NULL,
 FOREIGN KEY(transaction_id) REFERENCES transactions(transaction_id)
);
-- Import fraud_labels.csv separately with MySQL Workbench, after rules are frozen.
-- Check coverage before interpreting metrics: both counts must equal 50,000.
SELECT COUNT(*) AS label_count FROM evaluation_labels;
SELECT COUNT(*) AS joined_count FROM transactions t JOIN evaluation_labels l USING(transaction_id);
-- Chronological evaluation: last 20% of time span by ordered transaction count.
WITH ranked AS (
 SELECT transaction_id,ROW_NUMBER() OVER(ORDER BY timestamp_utc,transaction_id) AS rn,COUNT(*) OVER() AS n FROM transactions
), outcomes AS (
 SELECT l.simulated_fraud_label AS actual, IF(a.transaction_id IS NULL,0,1) AS predicted
 FROM ranked r JOIN evaluation_labels l USING(transaction_id)
 LEFT JOIN v_fraud_alerts a USING(transaction_id)
 WHERE r.rn>FLOOR(r.n*0.8)
), counts AS (
 SELECT SUM(actual=1 AND predicted=1) AS tp,SUM(actual=0 AND predicted=1) AS fp,SUM(actual=1 AND predicted=0) AS fn,SUM(actual=0 AND predicted=0) AS tn FROM outcomes
)
SELECT *, ROUND(100*tp/NULLIF(tp+fp,0),2) AS precision_pct,ROUND(100*tp/NULLIF(tp+fn,0),2) AS recall_pct,ROUND(100*fp/NULLIF(fp+tn,0),2) AS false_positive_rate_pct FROM counts;

SELECT l.scenario_type,COUNT(*) AS labeled_count,COUNT(a.transaction_id) AS flagged_count
FROM evaluation_labels l LEFT JOIN v_fraud_alerts a USING(transaction_id)
GROUP BY l.scenario_type ORDER BY l.scenario_type;

SELECT channel,risk_tier,COUNT(*) AS alerts,SUM(amount_usd) AS flagged_exposure_usd
FROM v_fraud_alerts GROUP BY channel,risk_tier ORDER BY channel,risk_tier;
