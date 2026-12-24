# Phase 3D — Detection optimization

## Approach
Retain the original rules and add a peer amount baseline grouped by channel and account segment. Fit median amounts on the first 10,000 chronological records without labels. On records 10,001–40,000, compare candidate peer thresholds using labels only for evaluation. Choose a candidate with development precision at least 90%, false-positive rate below 2%, and highest recall among the tested candidates satisfying both constraints. New peer alerts are assigned a minimum score of 30; existing risk scores are preserved.

## Preliminary local reference results
These are independent local calculations, not live MySQL execution. The same last 10,000 records were previously reviewed in Phase 3C, so this is a reused comparison sample, not a fresh independent holdout.

| Metric | Development original | Development optimized | Comparison original | Comparison optimized |
|---|---:|---:|---:|---:|
| Records | 30000 | 30000 | 10000 | 10000 |
| True positives | 1652 | 2081 | 544 | 671 |
| False positives | 89 | 219 | 27 | 61 |
| False negatives | 2581 | 2152 | 861 | 734 |
| True negatives | 25678 | 25548 | 8568 | 8534 |
| Precision | 94.89% | 90.48% | 95.27% | 91.67% |
| Recall | 39.03% | 49.16% | 38.72% | 47.76% |
| False-positive rate | 0.35% | 0.85% | 0.31% | 0.71% |

The comparison sample shows 127 additional true positives and 34 additional false positives. The 85% recall goal was not reached. The revised rules should be evaluated against a fresh synthetic dataset with independent seed and improved behavioral features before any generalization claims. MySQL execution and parity checks remain pending. All data and scoring assumptions are synthetic, not actual employer results.
