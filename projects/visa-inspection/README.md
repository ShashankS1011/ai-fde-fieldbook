# Real-image inspection pilot · VisA

Use real visual inspection images to answer a forward deployment question: **Can an image-scoring baseline route enough anomalous items to human review without overwhelming the review queue?**

The default object category is **candle**. VisA supplies real images and image-level labels, with masks available for anomalies. The customer, station workflow, escalation queue, and release decision are course simulations. The benchmark contains neither operator tickets nor verified plant outcomes for this case. The assistant's role is to suggest review. An image routed to the standard workflow still receives the site's ordinary inspection controls.

## 1. Acquire the data and record provenance

From the repository root, with Python 3.11+ and a clean environment:

```bash
python -m pip install -r projects/visa-inspection/requirements.txt
mkdir -p visa-data
curl -fL https://amazon-visual-anomaly.s3.us-west-2.amazonaws.com/VisA_20220922.tar -o visa-data/VisA_20220922.tar
curl -fL https://raw.githubusercontent.com/amazon-science/spot-diff/2a692ab575001cbde74d402d897a7286086c6199/split_csv/1cls.csv -o visa-data/1cls.csv
```

The uncompressed archive is approximately 1.93 GB. The evaluator reads it directly. Keep the dataset and generated image-level evidence outside Git commits. The reference CSV SHA-256 is `a48557e6033318cb90556f706196bc9d247a776a23ea51aecee5a80dd0332995`.

## 2. Set acceptance criteria before looking at test results

In the simulated kickoff, the quality lead owns image review criteria, the shift supervisor owns the queue, and the service owner owns pilot activation and disablement. For this exercise, use two illustrative entry gates for further staging:

- Route **at least 90% of labeled anomalous test images** to human review.
- Route **at most 20% of labeled normal test images** to additional human review.

These gates are teaching assumptions. Set actual thresholds using customer-approved risk and queue capacity. A benchmark pass would support further staging, while a benchmark miss holds the candidate. Use the [customer deployment roadmap](../inspection-pilot/deployment-roadmap.md) for the future integration and pilot gates.

## 3. Fit, calibrate, and evaluate

```bash
python projects/visa-inspection/evaluate.py --archive visa-data/VisA_20220922.tar --split visa-data/1cls.csv --category candle --output visa-data/candle-report.json
```

The script creates a deterministic fit/calibration partition inside the publisher's normal-only training split. It represents each image as a 12×12 RGB grid, fits the component means and scales on the fit subset, and chooses the 95th-percentile threshold using only calibration normals. The publisher's test partition is used to measure AUROC, anomaly review recall, false-review rate among normals, and total added review fraction. The report contains one result per test image.

An always-review policy gives a comparison point with full anomaly review and full normal-image review. The image baseline trades review coverage for a smaller queue. Measure that trade-off using both denominators. The test split's anomaly prevalence is specific to the dataset and should not be used to forecast a real queue.

## 4. Use the result in a delivery decision

1. Record how many labeled anomalies go to the standard workflow and how many labeled normals enter the review queue.
2. Inspect a small, predefined sample of each kind of error using the original images. Use source masks for qualitative investigation where relevant. The baseline provides image-level scores and does not evaluate localization.
3. Record go, conditional go, or hold for **further staging**, with evidence for each gate. If you develop a better candidate after looking at these results, use a separate untouched evaluation set for any fresh performance claim.
4. Draft a shadow integration contract. Send only an approved image reference, score, candidate route, model revision, and correlation ID to the review flow. Keep the existing inspection authority and procedures in effect. Consider using the [safety and security](../inspection-pilot/safety-security.md), [privacy](../inspection-pilot/privacy.md), and [governance](../inspection-pilot/governance.md) guides when planning customer staging.

## Dataset credit and terms

VisA (Visual Anomaly), by Yang Zou, Jongheon Jeong, Latha Pemula, Dongqing Zhang, and Onkar Dabeer. *SPot-the-Difference Self-Supervised Pre-training for Anomaly Detection and Segmentation* (2022). [Paper](https://arxiv.org/abs/2207.14315) · [Official dataset](https://registry.opendata.aws/visa/) · [Publisher repository](https://github.com/amazon-science/spot-diff). Accessed December 19, 2026.

The [publisher's dataset license](https://github.com/amazon-science/spot-diff/blob/2a692ab575001cbde74d402d897a7286086c6199/LICENSE-DATASET) is [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The fieldbook code and course materials are MIT-licensed. The repository does not redistribute the image archive or source split. The evaluator resizes images in memory to compute features.

## Reference run

See the [worked evaluation and release decision](reference-results.md) for measured results from the publisher archive.

The [paired capsules comparison](candidate-comparison.md) evaluates a patch-texture candidate against the RGB grid on the same real test images and applies the exercise's release gates.
