PRAGMA foreign_keys = ON;
CREATE TABLE accounts (
 account_id TEXT PRIMARY KEY, customer_id TEXT NOT NULL, account_segment TEXT NOT NULL CHECK(account_segment IN ('consumer','commercial')), open_date TEXT NOT NULL, home_country TEXT NOT NULL, device_id TEXT NOT NULL
);
CREATE TABLE transactions (
 transaction_id TEXT PRIMARY KEY, customer_id TEXT NOT NULL, account_id TEXT NOT NULL REFERENCES accounts(account_id), timestamp_utc TEXT NOT NULL, account_segment TEXT NOT NULL, channel TEXT NOT NULL CHECK(channel IN ('ACH','WIRE','DEBIT','CREDIT','ONLINE','OTHER')), amount_cents INTEGER NOT NULL CHECK(amount_cents > 0), beneficiary_id TEXT NOT NULL, home_country TEXT NOT NULL, country_code TEXT NOT NULL, device_id TEXT NOT NULL, transaction_status TEXT NOT NULL
);
CREATE INDEX idx_transactions_account_time ON transactions(account_id,timestamp_utc);
CREATE INDEX idx_transactions_channel_time ON transactions(channel,timestamp_utc);
CREATE INDEX idx_transactions_beneficiary ON transactions(account_id,beneficiary_id,timestamp_utc);
