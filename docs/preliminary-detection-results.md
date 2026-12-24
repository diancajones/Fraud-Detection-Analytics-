# Phase 3C — Preliminary detection performance

## Method and status
An independent local reference calculation of the published MySQL rules was run against the approved synthetic dataset (50,000 transactions; 7,000 simulated fraud labels). Labels were read only after scoring. This is not execution on a MySQL server; SQL parity and live database verification remain pending.

| Metric | Entire dataset | Last 20% chronological holdout |
|---|---:|---:|
| Transactions | 50,000 | 10,000 |
| True positives | 2,716 | 544 |
| False positives | 158 | 27 |
| False negatives | 4,284 | 861 |
| True negatives | 42,842 | 8,568 |
| Precision | 94.50% | 95.27% |
| Recall | 38.80% | 38.72% |
| False-positive rate | 0.37% | 0.31% |
| Flagged exposure | $9,006,205.13 | $1,498,054.18 |

Full-dataset alerts: 2,874 (32 critical, 327 high, 2,515 moderate).

## Scenario results
| Scenario | Labeled | Flagged |
|---|---:|---:|
| Unauthorized ACH | 1150 | 27 |
| Unauthorized wire | 1050 | 15 |
| Account takeover | 950 | 950 |
| Identity misuse | 700 | 700 |
| Duplicate payment | 450 | 450 |
| High velocity | 500 | 500 |
| Geographic anomaly | 350 | 10 |
| Unusual amount | 450 | 6 |
| Commercial fraud | 800 | 23 |
| Vendor payment fraud | 600 | 35 |

## Findings and limitations
The initial rules favor precision over recall. The minimum history requirement limits amount-based rules in sparse synthetic account histories. The enriched fraud distribution, simplified timing and injected device/duplicate indicators limit generalization. Perfect synthetic scenario detection is not evidence of production effectiveness. Exposure is flagged payment value, not actual losses or savings. Improve features and calibrate on development data; reserve a fresh untouched evaluation set after reviewing this holdout. Do not attribute the simulated results to Bank of America. No rule changes were made in this phase.
