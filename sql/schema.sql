-- MySQL 8.0.16+; dedicated synthetic portfolio database.
CREATE DATABASE IF NOT EXISTS fraud_portfolio CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci;
USE fraud_portfolio;
CREATE TABLE IF NOT EXISTS accounts (
 account_id VARCHAR(20) PRIMARY KEY,
 customer_id VARCHAR(20) NOT NULL,
 account_segment ENUM('consumer','commercial') NOT NULL,
 open_date DATE NOT NULL,
 home_country CHAR(2) NOT NULL,
 device_id VARCHAR(30) NOT NULL
) ENGINE=InnoDB;
CREATE TABLE IF NOT EXISTS transactions (
 transaction_id VARCHAR(20) PRIMARY KEY,
 customer_id VARCHAR(20) NOT NULL,
 account_id VARCHAR(20) NOT NULL,
 timestamp_utc DATETIME NOT NULL,
 account_segment ENUM('consumer','commercial') NOT NULL,
 channel ENUM('ACH','WIRE','DEBIT','CREDIT','ONLINE','OTHER') NOT NULL,
 amount_usd DECIMAL(16,2) NOT NULL CHECK (amount_usd > 0),
 beneficiary_id VARCHAR(40) NOT NULL,
 home_country CHAR(2) NOT NULL,
 country_code CHAR(2) NOT NULL,
 device_id VARCHAR(30) NOT NULL,
 transaction_status VARCHAR(20) NOT NULL,
 CONSTRAINT fk_transaction_account FOREIGN KEY (account_id) REFERENCES accounts(account_id),
 INDEX idx_account_time (account_id,timestamp_utc),
 INDEX idx_channel_time (channel,timestamp_utc),
 INDEX idx_beneficiary_time (account_id,beneficiary_id,timestamp_utc)
) ENGINE=InnoDB;
