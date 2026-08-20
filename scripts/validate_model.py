"""
Run this once to get accuracy metrics (mAP, precision, recall) on your
Roboflow validation split.

Usage:
    python scripts/validate_model.py
"""
import json
import os
import sys

# allow running this script directly from the scripts/ folder
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from ultralytics import YOLO
from app.config import MODEL_PATH, DATA_YAML


def main():
    model = YOLO(MODEL_PATH)
    metrics = model.val(data=DATA_YAML, split="val")

    results = {
        "mAP50": float(metrics.box.map50),
        "mAP50-95": float(metrics.box.map),
        "precision": float(metrics.box.mp),
        "recall": float(metrics.box.mr),
        "per_class_AP50": {
            model.names[i]: float(metrics.box.ap50[i]) for i in model.names
        },
    }

    os.makedirs("results", exist_ok=True)
    out_path = os.path.join("results", "validation_metrics.json")
    with open(out_path, "w") as f:
        json.dump(results, f, indent=2)

    print(json.dumps(results, indent=2))
    print(f"\nSaved to {out_path}")


if __name__ == "__main__":
    main()
