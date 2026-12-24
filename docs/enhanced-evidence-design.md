# Phase 3F — Enhanced evidence model

Preserve the original dataset and results. Create a versioned synthetic evidence extension for 50,000 transactions with 7,000 simulated fraud labels. Detection remains MySQL-based; Python is a synthetic-data preparation utility only.

## Evidence tables
- Authentication events: event ID, account ID, UTC time, authentication outcome, device identifier.
- Beneficiary history: account ID, beneficiary identifier, enrollment time, modification time.
- Payment authorization: transaction ID, expected approval count, observed approval count, authorization verification status.
- Customer payment history: account ID, channel, historical observation period, count, amount distribution.

## Design controls
Evidence must be available at transaction time, with realistic missing values and overlapping legitimate and fraud patterns. Never use the fraud label or scenario name as a detection input. Separate development and evaluation data, freeze the rules before testing, and preserve original results. Report the achieved confusion matrix and recall, precision and false-positive rate. A synthetic result does not establish production performance.

## Acceptance
Recall >= 85%, precision >= 90%, false-positive rate < 2%. For an evaluation set with 7,000 fraud labels, at least 5,950 must be detected. Actual metrics and MySQL execution must be verified before declaring completion.

Status: enhanced evidence design approved; generation, implementation and evaluation pending.
