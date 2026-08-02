#!/usr/bin/env python3
"""
Standalone CLI Prediction & Visualizer Utility.
Usage:
    # Single image prediction
    python scripts/predict.py --source path/to/image.jpg

    # Directory prediction with saved annotated output
    python scripts/predict.py --source path/to/folder --save-visual --output-json predictions.json
"""

import argparse
import os
import sys
import json
import glob
import yaml
from pathlib import Path

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
WEIGHTS_DIR = os.path.join(BASE_DIR, "weights")
CATEGORIES_FILE = os.path.join(BASE_DIR, "config", "categories.yaml")

def get_latest_model_path() -> str:
    # Search for latest donation_detector_v*.pt or custom_yolo*.pt weights
    pattern = os.path.join(WEIGHTS_DIR, "donation_detector_v*.pt")
    matches = glob.glob(pattern)
    if matches:
        # Sort by version number
        matches.sort(key=lambda x: os.path.getmtime(x), reverse=True)
        return matches[0]

    # Fallback search
    all_pts = glob.glob(os.path.join(WEIGHTS_DIR, "*.pt"))
    if all_pts:
        all_pts.sort(key=lambda x: os.path.getmtime(x), reverse=True)
        return all_pts[0]

    # Standard fallback
    return os.path.join(BASE_DIR, "yolo26s.pt")

def load_category_mapping():
    if not os.path.exists(CATEGORIES_FILE):
        return {}
    with open(CATEGORIES_FILE, "r", encoding="utf-8") as f:
        categories = yaml.safe_load(f) or {}

    item_to_cat = {}
    for cat_name, items in categories.items():
        if items:
            for item in items:
                item_to_cat[item.lower().strip()] = cat_name
    return item_to_cat

def run_prediction(source_path: str, confidence_threshold: float, save_visual: bool, output_json: str):
    model_path = get_latest_model_path()
    print(f"Loading YOLO Model from: {model_path}")
    print(f"Confidence Threshold: {confidence_threshold}")

    if not os.path.exists(model_path):
        print(f"Error: Model weights not found at {model_path}")
        sys.exit(1)

    from ultralytics import YOLO
    model = YOLO(model_path)

    category_map = load_category_mapping()

    # Determine input files
    if os.path.isdir(source_path):
        image_paths = glob.glob(os.path.join(source_path, "*.jpg")) + glob.glob(os.path.join(source_path, "*.png"))
    elif os.path.isfile(source_path):
        image_paths = [source_path]
    else:
        print(f"Error: Source path '{source_path}' does not exist.")
        sys.exit(1)

    if not image_paths:
        print(f"No images found at source: {source_path}")
        sys.exit(0)

    results_summary = []

    out_visual_dir = os.path.join(BASE_DIR, "runs", "predict")
    if save_visual:
        os.makedirs(out_visual_dir, exist_ok=True)

    for img_path in image_paths:
        results = model(img_path, conf=confidence_threshold)
        res = results[0]

        detected_items = []
        if res.boxes is not None:
            for box in res.boxes:
                cls_id = int(box.cls[0].item())
                conf = round(float(box.conf[0].item()), 4)
                raw_label = res.names.get(cls_id, f"class_{cls_id}").lower()
                category = category_map.get(raw_label, "Other")
                donatable = (category != "Other")

                detected_items.append({
                    "item_name": raw_label.capitalize(),
                    "category": category,
                    "confidence": conf,
                    "quantity": 1,
                    "donatable": donatable
                })

        item_summary = {
            "image": os.path.basename(img_path),
            "detection_count": len(detected_items),
            "detections": detected_items
        }
        results_summary.append(item_summary)

        print(f"\nImage: {os.path.basename(img_path)} | Detections: {len(detected_items)}")
        for item in detected_items:
            print(f"  - {item['item_name']} | Category: {item['category']} | Conf: {item['confidence']} | Donatable: {item['donatable']}")

        if save_visual:
            save_path = os.path.join(out_visual_dir, os.path.basename(img_path))
            res.save(filename=save_path)
            print(f"  Saved annotated image to: {save_path}")

    if output_json:
        with open(output_json, "w", encoding="utf-8") as f:
            json.dump(results_summary, f, indent=2)
        print(f"\n[OK] Exported predictions to JSON: {output_json}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="CLI Object Detection Predictor")
    parser.add_argument("--source", required=True, help="Path to image or directory")
    parser.add_argument("--conf", type=float, default=0.35, help="Confidence threshold (default 0.35)")
    parser.add_argument("--save-visual", action="store_true", help="Save annotated visualization images")
    parser.add_argument("--output-json", help="Path to export JSON predictions")
    args = parser.parse_args()

    run_prediction(args.source, args.conf, args.save_visual, args.output_json)
