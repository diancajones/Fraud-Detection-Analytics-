-- MySQL 8.0.16+. Run after sql/fraud_detection.sql.
-- Preserve original views. Peer medians use first 10,000 chronological records only.
USE fraud_portfolio;
CREATE OR REPLACE VIEW v_peer_median AS
WITH ordered_transactions AS (
 SELECT t.*, ROW_NUMBER() OVER(ORDER BY timestamp_utc,transaction_id) AS seq FROM transactions t
), ranked AS (
 SELECT channel, account_segment, amount_usd,
 ROW_NUMBER() OVER(PARTITION BY channel,account_segment ORDER BY amount_usd,transaction_id) AS rn,
 COUNT(*) OVER(PARTITION BY channel,account_segment) AS n
 FROM ordered_transactions WHERE seq<=10000
)
SELECT channel,account_segment,AVG(amount_usd) AS median_amount
FROM ranked WHERE rn IN (FLOOR((n+1)/2),FLOOR((n+2)/2))
GROUP BY channel,account_segment;

CREATE OR REPLACE VIEW v_optimized_scores AS
WITH ordered_scores AS (
 SELECT s.*,ROW_NUMBER() OVER(ORDER BY timestamp_utc,transaction_id) AS seq FROM v_fraud_scores s
), indicators AS (
 SELECT s.*,p.median_amount,
 IF(s.seq>10000 AND s.amount_usd>=6*p.median_amount AND s.first_seen_beneficiary=1 AND s.has_history=1,1,0) AS peer_new_payee,
 IF(s.seq>10000 AND s.amount_usd>=10*p.median_amount,1,0) AS peer_extreme_amount
 FROM ordered_scores s JOIN v_peer_median p USING(channel,account_segment)
)
SELECT i.*,GREATEST(risk_score,30*peer_new_payee,30*peer_extreme_amount) AS optimized_score,
 CONCAT_WS(';',NULLIF(reason_codes,''),IF(peer_new_payee,'PEER_NEW_PAYEE_AMOUNT',NULL),IF(peer_extreme_amount,'PEER_EXTREME_AMOUNT',NULL)) AS optimized_reasons
FROM indicators i;

CREATE OR REPLACE VIEW v_optimized_alerts AS
SELECT transaction_id,account_id,timestamp_utc,channel,account_segment,amount_usd,
 optimized_score AS risk_score,optimized_reasons AS reason_codes,
 CASE WHEN optimized_score>=80 THEN 'Critical' WHEN optimized_score>=60 THEN 'High' ELSE 'Moderate' END AS risk_tier
FROM v_optimized_scores WHERE optimized_score>=30;
