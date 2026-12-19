"""Compare review routes on paired VisA test images."""
import argparse
import json
from pathlib import Path


def index_predictions(report):
    rows = report["predictions"]
    indexed = {row["image"]: row for row in rows}
    if not rows or len(indexed) != len(rows):
        raise ValueError("Each report must have a unique row per test image")
    if any(row["label"] not in {"normal", "anomaly"} or
           row["route"] not in {"standard_workflow", "human_review"} for row in rows):
        raise ValueError("Unexpected label or review route")
    return indexed


def compare(baseline, candidate):
    for key in ("dataset", "category", "split_sha256"):
        if baseline[key] != candidate[key]:
            raise ValueError(f"Reports disagree on {key}")
    reference = index_predictions(baseline)
    proposed = index_predictions(candidate)
    if reference.keys() != proposed.keys():
        raise ValueError("Reports must cover identical test images")
    paired = {label: dict(both_review=0, baseline_only=0, candidate_only=0,
                          neither_reviews=0) for label in ("anomaly", "normal")}
    for image, old in reference.items():
        new = proposed[image]
        if old["label"] != new["label"]:
            raise ValueError(f"Label mismatch for {image}")
        old_reviews = old["route"] == "human_review"
        new_reviews = new["route"] == "human_review"
        outcome = {
            (True, True): "both_review", (True, False): "baseline_only",
            (False, True): "candidate_only", (False, False): "neither_reviews",
        }[old_reviews, new_reviews]
        paired[old["label"]][outcome] += 1

    def review_rate(label):
        counts = paired[label]
        total = sum(counts.values())
        if not total:
            raise ValueError("Both labels are required for the release gates")
        return (counts["both_review"] + counts["candidate_only"]) / total

    recall = review_rate("anomaly")
    false_review = review_rate("normal")
    return {
        "category": baseline["category"],
        "baseline": baseline["method"],
        "candidate": candidate["method"],
        "paired_counts": paired,
        "candidate_anomaly_review_rate": recall,
        "candidate_normal_review_rate": false_review,
        "example_gates": {"anomaly_review_at_least": 0.90, "normal_review_at_most": 0.20},
        "recommendation": "further_staging" if recall >= 0.90 and false_review <= 0.20
        else "hold",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("baseline", type=Path)
    parser.add_argument("candidate", type=Path)
    args = parser.parse_args()
    try:
        baseline = json.loads(args.baseline.read_text(encoding="utf-8"))
        candidate = json.loads(args.candidate.read_text(encoding="utf-8"))
        print(json.dumps(compare(baseline, candidate), indent=2))
    except (OSError, ValueError, KeyError) as error:
        parser.exit(2, f"Comparison failed: {error}\n")


if __name__ == "__main__":
    main()
