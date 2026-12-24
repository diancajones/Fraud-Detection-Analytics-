# Phase 3E — Current dataset feasibility test

A local reference experiment fitted a logistic score using observable transaction features: log amount relative to channel/segment median, first-seen beneficiary with history, device change, prior-hour activity, cross-border activity, duplicate payment, commercial segment and ACH/wire channel. No scenario labels were used as scoring inputs. The first 10,000 chronological records established medians; records 10,001–30,000 fitted coefficients; 30,001–40,000 calibrated thresholds; the previously reviewed final 10,000 records served as a comparison sample. This was an exploratory local calculation, not execution of a new MySQL engine.

| Operating point | Calibration recall | Comparison recall | Comparison precision | Comparison false-positive rate |
|---|---:|---:|---:|---:|
| Precision-focused | 61.57% | 59.86% | 90.14% | 1.07% |
| Recall-focused | 85.06% | 83.63% | 61.36% | 8.61% |

Comparison counts: precision-focused TP 841, FP 92, FN 564, TN 8503; recall-focused TP 1175, FP 740, FN 230, TN 7855.

The three acceptance targets (recall >=85%, precision >=90%, false-positive rate <2%) have not been jointly demonstrated. The current synthetic dataset has substantial overlap between legitimate and fraud amount/beneficiary patterns. Additional authorization, beneficiary change and authentication evidence could support further detection, but would require a separately versioned simulation and independent evaluation. Do not overwrite the original rules or claim 85% verified performance. Live MySQL execution remains pending.
