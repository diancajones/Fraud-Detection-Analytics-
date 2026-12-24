-- MySQL 8.0.16+ | independent synthetic portfolio
USE fraud_portfolio;
-- Historical features use only transactions strictly earlier than the current event.
CREATE OR REPLACE VIEW v_transaction_features AS
SELECT t.*,
 a.device_id AS baseline_device,
 (SELECT COUNT(*) FROM transactions p WHERE p.account_id=t.account_id AND p.timestamp_utc<t.timestamp_utc AND p.timestamp_utc>=t.timestamp_utc-INTERVAL 1 HOUR) AS prior_hour_count,
 (SELECT AVG(p.amount_usd) FROM transactions p WHERE p.account_id=t.account_id AND p.channel=t.channel AND p.timestamp_utc<t.timestamp_utc AND p.timestamp_utc>=t.timestamp_utc-INTERVAL 30 DAY) AS prior_avg_amount,
 (SELECT COUNT(*) FROM transactions p WHERE p.account_id=t.account_id AND p.channel=t.channel AND p.timestamp_utc<t.timestamp_utc AND p.timestamp_utc>=t.timestamp_utc-INTERVAL 30 DAY) AS prior_amount_count,
 EXISTS(SELECT 1 FROM transactions p WHERE p.account_id=t.account_id AND p.channel=t.channel AND p.beneficiary_id=t.beneficiary_id AND p.amount_usd=t.amount_usd AND p.timestamp_utc<t.timestamp_utc AND p.timestamp_utc>=t.timestamp_utc-INTERVAL 24 HOUR) AS possible_duplicate,
 NOT EXISTS(SELECT 1 FROM transactions p WHERE p.account_id=t.account_id AND p.beneficiary_id=t.beneficiary_id AND p.timestamp_utc<t.timestamp_utc) AS first_seen_beneficiary,
 EXISTS(SELECT 1 FROM transactions p WHERE p.account_id=t.account_id AND p.timestamp_utc<t.timestamp_utc) AS has_history
FROM transactions t JOIN accounts a ON a.account_id=t.account_id;

CREATE OR REPLACE VIEW v_fraud_indicators AS
SELECT f.*,
 (channel='ACH' AND has_history=1 AND first_seen_beneficiary=1 AND prior_amount_count>=3 AND amount_usd>3*prior_avg_amount) AS ach_review,
 (channel='WIRE' AND has_history=1 AND first_seen_beneficiary=1 AND prior_amount_count>=3 AND amount_usd>3*prior_avg_amount) AS wire_review,
 (device_id<>baseline_device) AS device_change,
 (prior_hour_count>=1) AS velocity_review,
 (country_code<>home_country) AS geography_review,
 IF(prior_amount_count>=3 AND amount_usd>3*prior_avg_amount,1,0) AS amount_review,
 (account_segment='commercial' AND channel IN ('ACH','WIRE') AND has_history=1 AND first_seen_beneficiary=1) AS commercial_payment_review
FROM v_transaction_features f;

CREATE OR REPLACE VIEW v_fraud_scores AS
SELECT i.*,
 LEAST(100, 25*ach_review + 25*wire_review + 40*device_change + 30*velocity_review + 15*geography_review + 25*amount_review + 45*possible_duplicate + 15*commercial_payment_review) AS risk_score,
 CONCAT_WS(';',IF(ach_review,'ACH_ANOMALY',NULL),IF(wire_review,'WIRE_ANOMALY',NULL),IF(device_change,'DEVICE_CHANGE',NULL),IF(velocity_review,'VELOCITY',NULL),IF(geography_review,'CROSS_BORDER',NULL),IF(amount_review,'AMOUNT_ANOMALY',NULL),IF(possible_duplicate,'POSSIBLE_DUPLICATE',NULL),IF(commercial_payment_review,'COMMERCIAL_NEW_PAYEE',NULL)) AS reason_codes
FROM v_fraud_indicators i;

CREATE OR REPLACE VIEW v_fraud_alerts AS
SELECT transaction_id,account_id,timestamp_utc,channel,account_segment,amount_usd,risk_score,reason_codes,
 CASE WHEN risk_score>=80 THEN 'Critical' WHEN risk_score>=60 THEN 'High' WHEN risk_score>=30 THEN 'Moderate' ELSE 'Low' END AS risk_tier
FROM v_fraud_scores WHERE risk_score>=30;

-- Investigation queue: review indicators, never treat a score as confirmed fraud.
SELECT * FROM v_fraud_alerts ORDER BY risk_score DESC,timestamp_utc,transaction_id;
