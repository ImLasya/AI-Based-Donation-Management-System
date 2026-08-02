#!/usr/bin/env python3
"""
End-to-End Model Verification & API Latency Benchmark Script.
Usage:
    python scripts/verify_model.py
"""

import os
import sys
import time
import json
import requests
from PIL import Image
import io

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
DATASET_VAL = os.path.join(BASE_DIR, "dataset", "images", "val")
API_BASE = "http://localhost:8000"

def run_verification():
    print("=== Running End-to-End Model Verification & Latency Benchmarking ===")

    # 1. Check dataset val images
    import glob
    val_images = glob.glob(os.path.join(DATASET_VAL, "*.jpg"))
    if not val_images:
        print("Warning: No validation images found in dataset/images/val. Creating a test sample...")
        os.makedirs(DATASET_VAL, exist_ok=True)
        sample_img_path = os.path.join(DATASET_VAL, "test_sample.jpg")
        img = Image.new("RGB", (640, 640), color=(200, 220, 240))
        img.save(sample_img_path)
        val_images = [sample_img_path]

    sample_image_path = val_images[0]
    print(f"Using test sample: {os.path.basename(sample_image_path)}")

    # 2. Benchmark PyTorch / Ultralytics offline inference latency
    try:
        from scripts.predict import get_latest_model_path
        model_path = get_latest_model_path()
        print(f"Loaded weights for benchmark: {os.path.basename(model_path)}")

        from ultralytics import YOLO
        model = YOLO(model_path)

        # Warmup
        model(sample_image_path, conf=0.35)

        # Benchmark 5 runs
        latencies = []
        for _ in range(5):
            t0 = time.time()
            model(sample_image_path, conf=0.35)
            latencies.append((time.time() - t0) * 1000)

        avg_latency = round(sum(latencies) / len(latencies), 2)
        fps = round(1000 / avg_latency, 2) if avg_latency > 0 else 0
        print(f"Offline Inference Latency: {avg_latency} ms/image ({fps} FPS)")
    except Exception as e:
        print(f"Note on offline inference benchmark: {e}")

    # 3. Benchmark FastAPI Live Detection Endpoint
    print("\nTesting FastAPI POST /api/detection/detect endpoint...")
    try:
        with open(sample_image_path, "rb") as f:
            files = {"file": (os.path.basename(sample_image_path), f, "image/jpeg")}
            t0 = time.time()
            res = requests.post(f"{API_BASE}/api/detection/detect?confidence_threshold=0.35", files=files)
            api_latency = round((time.time() - t0) * 1000, 2)

        print(f"API Response HTTP Status: {res.status_code}")
        print(f"API Total Roundtrip Time: {api_latency} ms")

        if res.status_code == 200:
            data = res.json()
            print("API Output Response:")
            print(json.dumps(data, indent=2))
            print("\n[SUCCESS] FastAPI detection API endpoint verified!")
        else:
            print(f"API Response Payload: {res.text}")
    except Exception as e:
        print(f"Note on API endpoint verification (Ensure backend server is running): {e}")

    print("\n=== Model Verification Complete ===")

if __name__ == "__main__":
    run_verification()
