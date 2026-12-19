# VisA capsules · Paired candidate comparison

**Staging decision: hold.** On the same 160 capsules test images, patch texture ranked anomalies more effectively and routed four more labeled anomalies to review than the RGB grid. It still missed 72 of 100 anomalies at its normal-calibrated operating point. The exercise requires at least 90% anomaly review and at most 20% normal-image review to recommend further staging.

| Measure | RGB-grid baseline | Patch-texture candidate |
| --- | ---: | ---: |
| AUROC | 0.5980 | 0.7047 |
| Anomalies routed to review | 24 / 100 | 28 / 100 |
| Normal images routed to review | 1 / 60 | 4 / 60 |
| Total routed to review | 25 / 160 | 32 / 160 |

## What changed on individual cases

| Test label | Both reviewed | RGB grid only | Patch texture only | Neither reviewed |
| --- | ---: | ---: | ---: | ---: |
| Anomaly | 17 | 7 | 11 | 65 |
| Normal | 1 | 0 | 3 | 56 |

The candidate picked up 11 anomalies the baseline missed and stopped flagging seven that the baseline caught. This shows a change in failure patterns as well as a net improvement. The 65 missed by both are a natural group for error analysis. Use the image IDs in the generated reports to inspect a predefined sample from each disagreement group. Any model or threshold decisions informed by these images belong to development and need a separate untouched evaluation split for fresh claims.

## Reproduce the comparison

Follow the [data setup](README.md) and run from the repository root:

```bash
python projects/visa-inspection/evaluate.py --archive visa-data/VisA_20220922.tar --split visa-data/1cls.csv --category capsules --method rgb-grid --output visa-data/capsules-grid.json
python projects/visa-inspection/evaluate.py --archive visa-data/VisA_20220922.tar --split visa-data/1cls.csv --category capsules --method patch-texture --output visa-data/capsules-texture.json
python projects/visa-inspection/compare.py visa-data/capsules-grid.json visa-data/capsules-texture.json
```

Both methods fit on 434 normal capsules images and calibrate on 108 different normal capsules images from the official training partition. They use the same test partition and split hash recorded in the [reference run](reference-results.md). The patched candidate computes local intensity and gradient summaries on a 12×12 grid of tiles. It fits a normal reference at each tile location and averages the highest-scoring 10% of tile locations (rounding down). The thresholds are fixed at the 95th percentile of each method's calibration scores before scoring test images. The comparison tool joins on the original image path, verifies that the labels match, and applies the two exercise gates.

## Customer release review exercise

Act as the delivery engineer and explain to the quality lead why the higher AUROC did not change the decision. Record who owns the next experiment, how reviewed images will be tracked, and how the existing inspection process continues during a hold. Propose a better localized candidate or an image-registration step, and document what evidence would justify using it in staging. These numbers are from offline VisA images. The pilot decision and staffing assumptions are simulated.
