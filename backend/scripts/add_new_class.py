#!/usr/bin/env python3
"""
CLI Helper Tool to add a new item class to categories.yaml and dataset configuration.
Usage:
    python scripts/add_new_class.py --class_name sweater --category Clothing
"""

import argparse
import os
import sys
import yaml

CONFIG_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "config"))
CATEGORIES_FILE = os.path.join(CONFIG_DIR, "categories.yaml")
DATASET_YAML = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "dataset", "dataset.yaml"))

VALID_CATEGORIES = [
    "Clothing", "Education", "Electronics", "Household", 
    "Food", "Toys", "Medical", "Other"
]

def add_class(class_name: str, category: str):
    class_clean = class_name.strip().lower()
    cat_clean = category.strip().capitalize()
    
    if cat_clean not in VALID_CATEGORIES:
        print(f"Error: Category '{category}' is invalid. Allowed: {VALID_CATEGORIES}")
        sys.exit(1)

    if not os.path.exists(CATEGORIES_FILE):
        print(f"Error: Categories file missing at {CATEGORIES_FILE}")
        sys.exit(1)

    with open(CATEGORIES_FILE, "r", encoding="utf-8") as f:
        categories = yaml.safe_load(f) or {}

    # Check if class already exists
    all_classes = set()
    for cat, items in categories.items():
        if items:
            for item in items:
                all_classes.add(item.lower())

    if class_clean in all_classes:
        print(f"Class '{class_clean}' is already registered in categories.yaml!")
    else:
        if cat_clean not in categories or categories[cat_clean] is None:
            categories[cat_clean] = []
        categories[cat_clean].append(class_clean)

        with open(CATEGORIES_FILE, "w", encoding="utf-8") as f:
            yaml.dump(categories, f, sort_keys=False)

        print(f"[OK] Added '{class_clean}' under category '{cat_clean}' in categories.yaml")

    # Update dataset.yaml if it exists
    if os.path.exists(DATASET_YAML):
        try:
            with open(DATASET_YAML, "r", encoding="utf-8") as f:
                dataset_cfg = yaml.safe_load(f) or {}

            names = dataset_cfg.get("names", {})
            if isinstance(names, dict):
                existing_names = list(names.values())
            else:
                existing_names = list(names)

            if class_clean not in existing_names:
                existing_names.append(class_clean)
                new_names = {i: name for i, name in enumerate(existing_names)}
                dataset_cfg["names"] = new_names
                dataset_cfg["nc"] = len(new_names)

                with open(DATASET_YAML, "w", encoding="utf-8") as f:
                    yaml.dump(dataset_cfg, f, sort_keys=False)

                print(f"[OK] Updated dataset.yaml with class '{class_clean}' (Total classes: {len(new_names)})")
        except Exception as e:
            print(f"Note: Could not update dataset.yaml: {e}")

    print("-----------------------------------------------------------")
    print("[IMPORTANT REMINDER]")
    print(f"Registering '{class_clean}' updates the configuration schema.")
    print("To detect this new class, you MUST run model retraining:")
    print("   python scripts/train_yolo.py")
    print("-----------------------------------------------------------\n")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Add a new class to categories.yaml")
    parser.add_argument("--class_name", required=True, help="Name of the item class (e.g. sweater)")
    parser.add_argument("--category", required=True, help="Category name (e.g. Clothing)")
    args = parser.parse_args()

    add_class(args.class_name, args.category)
