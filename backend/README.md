# DonateAI - Custom Object Detection ML Pipeline

This directory contains the machine learning pipeline and FastAPI backend service for automatic donation item detection, classification, and eligibility assessment.

---

## 📁 Directory Structure

```text
backend/
├── config/
│   └── categories.yaml         # Dynamic item label to category mapping
├── dataset/                    # Generated YOLO formatted dataset
│   ├── dataset.yaml
│   ├── images/ (train, val)
│   └── labels/ (train, val)
├── weights/                    # Versioned trained weights & metadata
│   ├── donation_detector_v1.pt
│   ├── model_metadata.json
│   └── training_config.yaml
├── cache/                      # Resumable download & dataset cache
├── reports/                    # Dataset provenance & statistics report
│   └── dataset_report.md
├── scripts/
│   ├── download_and_merge_datasets.py  # Dataset fetcher & pre-validator
│   ├── train_yolo.py                  # Transfer learning fine-tuning script
│   ├── predict.py                     # Standalone CLI prediction tool
│   ├── add_new_class.py               # CLI tool to register new item classes
│   └── verify_model.py                # End-to-end latency & API verifier
├── tests/
│   └── test_detection_pipeline.py     # Unit test suite
├── main.py                     # FastAPI server entry point
├── config.py                   # Pydantic settings & env loader
└── services/
    └── donation_eligibility_service.py # Eligibility & category mapping logic
```

---

## 🚀 Quick Start Commands

### 1. Download & Prepare Dataset
Fetches public datasets from Kaggle / Open Images / COCO, normalizes labels, validates image integrity, and builds a balanced YOLO dataset:
```bash
python scripts/download_and_merge_datasets.py
```

### 2. Train Model
Runs transfer learning fine-tuning starting from `yolo26s.pt` (or `yolo11s.pt` / `yolov8s.pt` fallback):
```bash
python scripts/train_yolo.py
```
* **TensorBoard Monitoring**: `tensorboard --logdir runs/detect/train`
* **Outputs**: `backend/weights/donation_detector_v1.pt`, `donation_detector_v1.onnx`, `donation_detector_v1.torchscript`

### 3. CLI Prediction Utility
Run inference on single images or folders without starting FastAPI:
```bash
# Predict single image
python scripts/predict.py --source path/to/image.jpg

# Predict directory of images
python scripts/predict.py --source path/to/folder --save-visual --output-json predictions.json
```

### 4. Register a New Class
Add a new object label to `config/categories.yaml` and update dataset configs:
```bash
python scripts/add_new_class.py --class_name water_bottle --category Household
```
> **Note**: Updating `categories.yaml` updates configuration schema. You must re-run `train_yolo.py` to retrain the model on the new class.

### 5. Run Unit Tests
```bash
pytest tests/
```

---

## ⚙️ Backend Configuration (.env)

```env
# Base model fallback (yolo26s.pt -> yolo11s.pt -> yolov8s.pt)
YOLO_BASE_MODEL=yolo26s.pt

# Specific weight override (optional; defaults to latest donation_detector_v*.pt)
YOLO_MODEL_PATH=weights/donation_detector_v1.pt

# Confidence Threshold
YOLO_CONFIDENCE_THRESHOLD=0.35
```

---

## 🎯 API Endpoint Usage

`POST /api/detection/detect`
* Form Data: `file` (Image upload)
* Query Param: `confidence_threshold` (optional, e.g. `0.5`)

Response Example:
```json
{
  "status": "success",
  "detection_count": 1,
  "detections": [
    {
      "item_name": "T-Shirt",
      "category": "Clothing",
      "confidence": 0.96,
      "quantity": 1,
      "donatable": true,
      "review_required": false
    }
  ]
}
```
