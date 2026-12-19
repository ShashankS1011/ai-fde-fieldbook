"""Evaluate a human-review routing baseline on actual VisA images."""
import argparse
import csv
import hashlib
import io
import json
import tarfile
from pathlib import Path, PurePosixPath

import numpy as np
from PIL import Image, ImageOps


def load_split(path, category):
    with path.open(encoding="utf-8", newline="") as source:
        rows = [row for row in csv.DictReader(source) if row["object"] == category]
    if not rows:
        raise ValueError(f"No split records for category {category!r}")
    if len({row["image"] for row in rows}) != len(rows):
        raise ValueError("Duplicate image paths in the selected split")
    if any(row["split"] not in {"train", "test"} or
           row["label"] not in {"normal", "anomaly"} for row in rows):
        raise ValueError("Unexpected split or label")
    reference = [row for row in rows if row["split"] == "train"]
    test = [row for row in rows if row["split"] == "test"]
    if len(reference) < 2 or any(row["label"] != "normal" for row in reference):
        raise ValueError("The one-class training split must contain at least two normal images")
    if {row["label"] for row in test} != {"normal", "anomaly"}:
        raise ValueError("The test split must contain both labels")
    # Stable partition within the official training split. Never tune on test labels.
    reference.sort(key=lambda row: hashlib.sha256(row["image"].encode()).digest())
    calibration_size = max(1, len(reference) // 5)
    return reference[calibration_size:], reference[:calibration_size], test


def image_features(image, method):
    rgb = ImageOps.exif_transpose(image).convert("RGB")
    if method == "rgb-grid":
        grid = rgb.resize((12, 12), Image.Resampling.BOX)
        return np.asarray(grid, dtype=np.float64).ravel() / 255.0

    gray = np.asarray(rgb.convert("L").resize((96, 96), Image.Resampling.BOX),
                      dtype=np.float64) / 255.0
    horizontal = np.abs(np.diff(gray, axis=1, append=gray[:, -1:]))
    vertical = np.abs(np.diff(gray, axis=0, append=gray[-1:, :]))
    tiles = gray.reshape(12, 8, 12, 8)
    return np.stack([
        tiles.mean(axis=(1, 3)),
        tiles.std(axis=(1, 3)),
        horizontal.reshape(12, 8, 12, 8).mean(axis=(1, 3)),
        vertical.reshape(12, 8, 12, 8).mean(axis=(1, 3)),
    ], axis=-1)


def extract_features(archive, category, rows, method):
    wanted = {row["image"] for row in rows}
    features = {}
    with tarfile.open(archive, "r:") as source:
        for member in source:
            parts = PurePosixPath(member.name).parts
            if category not in parts:
                continue
            relative = "/".join(parts[parts.index(category):])
            if relative not in wanted or not member.isfile():
                continue
            if relative in features:
                raise ValueError(f"Duplicate archive member: {relative}")
            with source.extractfile(member) as stream:
                encoded = stream.read()
            with Image.open(io.BytesIO(encoded)) as image:
                features[relative] = image_features(image, method)
    missing = wanted - features.keys()
    if missing:
        raise ValueError(f"{len(missing)} images missing, including {min(missing)}")
    return features


def evaluate(archive, split, category, method="rgb-grid"):
    train, calibration, test = load_split(split, category)
    features = extract_features(archive, category, train + calibration + test, method)
    reference = np.stack([features[row["image"]] for row in train])
    center = reference.mean(axis=0)
    scale = np.maximum(reference.std(axis=0), 0.02)

    def score(row):
        standardized = (features[row["image"]] - center) / scale
        if method == "rgb-grid":
            return float(np.sqrt(np.mean(standardized ** 2)))
        tile_scores = np.sqrt(np.mean(standardized ** 2, axis=-1)).ravel()
        top_tiles = max(1, tile_scores.size // 10)
        return float(np.partition(tile_scores, -top_tiles)[-top_tiles:].mean())

    calibration_scores = [score(row) for row in calibration]
    threshold = float(np.quantile(calibration_scores, 0.95, method="higher"))
    predictions = []
    for row in test:
        value = score(row)
        predictions.append({"image": row["image"], "label": row["label"],
                            "score": value, "route": "human_review" if value > threshold
                            else "standard_workflow"})
    anomalies = [row for row in predictions if row["label"] == "anomaly"]
    normal = [row for row in predictions if row["label"] == "normal"]
    true_reviews = sum(row["route"] == "human_review" for row in anomalies)
    false_reviews = sum(row["route"] == "human_review" for row in normal)
    pairs = np.array([row["score"] for row in anomalies])[:, None] - np.array(
        [row["score"] for row in normal]
    )[None, :]
    return {
        "dataset": "VisA 20220922",
        "category": category,
        "method": method,
        "split_sha256": hashlib.sha256(split.read_bytes()).hexdigest(),
        "training_normals": len(train),
        "calibration_normals": len(calibration),
        "test_anomalies": len(anomalies),
        "test_normals": len(normal),
        "threshold": threshold,
        "auroc": float(np.mean((pairs > 0) + 0.5 * (pairs == 0))),
        "reviewed_anomalies": true_reviews,
        "unreviewed_anomalies": len(anomalies) - true_reviews,
        "reviewed_normals": false_reviews,
        "anomaly_recall": true_reviews / len(anomalies),
        "false_review_rate": false_reviews / len(normal),
        "review_fraction": (true_reviews + false_reviews) / len(test),
        "predictions": predictions,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--archive", type=Path, required=True)
    parser.add_argument("--split", type=Path, required=True)
    parser.add_argument("--category", default="candle")
    parser.add_argument("--method", choices=["rgb-grid", "patch-texture"], default="rgb-grid")
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    try:
        report = evaluate(args.archive, args.split, args.category, args.method)
        args.output.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    except (OSError, ValueError, tarfile.TarError, KeyError) as error:
        parser.exit(2, f"Evaluation failed: {error}\n")
    print(json.dumps({key: value for key, value in report.items() if key != "predictions"},
                     indent=2))


if __name__ == "__main__":
    main()
