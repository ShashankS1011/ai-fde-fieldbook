# VisA candle · Reference evaluation

**Decision: hold the candidate for further staging.** It missed the exercise's anomaly review gate. Keep the existing inspection and review process in effect while developing a candidate with better coverage.

| Measure | Always review | RGB-grid baseline |
| --- | ---: | ---: |
| Reviewed labeled anomalies | 100 / 100 | 27 / 100 |
| Reviewed labeled normals | 100 / 100 | 4 / 100 |
| Test images sent to human review | 200 / 200 | 31 / 200 |
| AUROC | 0.5000 (constant score) | 0.7731 |

The low normal-image review rate meets the exercise's at-most-20% gate. The anomaly review rate is 27%, below the 90% gate. The baseline left 73 labeled anomalies in the standard-workflow route. That route is an offline evaluation category and does not clear an item for release.

## Reproduction record

- Dataset: VisA `20220922` archive from the publisher.
- Category: candle, with 720 fit normals, 180 calibration normals, and 200 official test images.
- Runtime: Python 3.12.16, NumPy 2.3.5, Pillow 13.0.0.
- Calibration threshold: `1.2307871685`. Scores strictly above the threshold are sent to review.
- Archive SHA-256 from the downloaded copy: `2eb8690c803ab37de0324772964100169ec8ba1fa3f7e94291c9ca673f40f362`.
- Split SHA-256: `a48557e6033318cb90556f706196bc9d247a776a23ea51aecee5a80dd0332995`.

Interpret this as one benchmark result for one object category and a simple image-level baseline. The test partition has equal numbers of normal and anomalous images. Estimating production review workload requires the customer's actual product mix, anomaly prevalence, and operating processes. To compare another candidate after examining these results, reserve an untouched evaluation set and fix the operating threshold before scoring it.
