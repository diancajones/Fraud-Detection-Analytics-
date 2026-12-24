# Fraud investigation case study

Dianca Jones | Independent banking portfolio simulation inspired by professional fraud investigation experience.

## Case: suspicious commercial wire payment
Illustrative transaction (not a verified dataset record): a fictional business initiates a $24,750 wire to a first-seen beneficiary from an unfamiliar device. Assume adequate prior payment history establishes an amount anomaly.

| Indicator | Points |
|---|---:|
| Wire anomaly | 25 |
| Device change | 40 |
| Amount anomaly | 25 |
| Commercial new payee | 15 |
| Total (capped at 100) | 100 |

## Investigation
Review payment details, prior account activity and device history in MySQL. Compare recipient details and payment instructions against independently verified business records. Request authentication and approval evidence; document missing evidence. Escalate through authorized channels for independent confirmation.

## Disposition
Critical-priority suspected unauthorized payment; fraud is not confirmed. No real customer contact, payment blocking or financial loss occurred.

## Recommendations
Strengthen beneficiary verification, dual payment approval and authentication controls. Track detection recall and precision, review missed cases, and document investigator dispositions. Flagged payment value is potential exposure, not confirmed loss.

This educational scenario does not represent an actual Bank of America case or internal policy.
