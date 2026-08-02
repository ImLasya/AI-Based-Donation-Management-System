import io
import uuid
import logging
from PIL import Image
from fastapi import APIRouter, File, UploadFile, HTTPException, Query, status
from fastapi.responses import JSONResponse
from config import settings
import yolo_model

logger = logging.getLogger("uvicorn.error")

router = APIRouter(prefix="/api/detection", tags=["Object Detection"])

from services.donation_eligibility_service import DonationEligibilityService

@router.post("/detect")
async def detect_donation_items(
    file: UploadFile = File(...),
    confidence_threshold: float | None = Query(None)
):
    """
    Standard detection endpoint.
    Returns: item_name, category, confidence, quantity, donatable.
    """
    conf_thresh = confidence_threshold if confidence_threshold is not None else settings.YOLO_CONFIDENCE_THRESHOLD

    # Graceful handling if model weights missing
    if yolo_model.yolo_instance is None:
        logger.error(f"Detection requested but YOLO model unavailable. Context: {yolo_model.yolo_error}")
        return JSONResponse(
            status_code=503,
            content={
                "status": "error",
                "error": "No trained donation detector model found.",
                "message": "Run train_yolo.py or configure YOLO_MODEL_PATH."
            }
        )

    if not file.content_type.startswith("image/"):
        raise HTTPException(status_code=400, detail="Uploaded file is not a valid image format.")

    try:
        image_bytes = await file.read()
        image = Image.open(io.BytesIO(image_bytes))
    except Exception as e:
        logger.error(f"Failed to decode image: {e}")
        raise HTTPException(status_code=400, detail="Could not process image file.")

    try:
        results = yolo_model.yolo_instance(image, conf=conf_thresh)
        res = results[0]

        counts = {}
        conf_sums = {}

        if res.boxes is not None:
            for box in res.boxes:
                cls_id = int(box.cls[0].item())
                conf = float(box.conf[0].item())
                raw_label = res.names.get(cls_id, f"class_{cls_id}")
                
                display_name = DonationEligibilityService.get_display_label(raw_label)
                category = DonationEligibilityService.get_donation_category(raw_label)
                donatable = DonationEligibilityService.is_donatable(raw_label)

                key = (display_name, category, donatable)
                if key not in counts:
                    counts[key] = 0
                    conf_sums[key] = 0.0
                counts[key] += 1
                conf_sums[key] += conf

        detections = []
        for (display_name, category, donatable), qty in counts.items():
            avg_conf = round(conf_sums[(display_name, category, donatable)] / qty, 4)
            detections.append({
                "item_name": display_name,
                "category": category,
                "confidence": avg_conf,
                "quantity": qty,
                "donatable": donatable
            })

        return {
            "status": "success",
            "detection_count": len(detections),
            "detections": detections
        }
    except Exception as e:
        logger.error(f"Error executing YOLO inference: {e}")
        raise HTTPException(status_code=500, detail=f"Inference error: {str(e)}")


@router.post("/analyze")
async def analyze_image(file: UploadFile = File(...)):
    """
    Legacy analyze endpoint for backward compatibility.
    """
    if yolo_model.yolo_instance is None:
        logger.error(f"YOLO model requested but unavailable. Context: {yolo_model.yolo_error}")
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Object detection service is currently unavailable. Run train_yolo.py."
        )

    if not file.content_type.startswith("image/"):
        raise HTTPException(status_code=400, detail="Uploaded file is not a valid image format.")

    try:
        image_bytes = await file.read()
        image = Image.open(io.BytesIO(image_bytes))
        width, height = image.size
    except Exception as e:
        logger.error(f"Failed to decode uploaded image: {e}")
        raise HTTPException(status_code=400, detail="Could not process image.")

    try:
        results = yolo_model.yolo_instance(image, conf=settings.YOLO_CONFIDENCE_THRESHOLD)
        raw_detections = []
        donatable_detections = []
        rejected_detections = []
        result = results[0]

        for box in result.boxes:
            xyxy = box.xyxy[0].tolist()
            conf = float(box.conf[0])
            cls_id = int(box.cls[0])
            cls_name = result.names[cls_id]

            normalized_label = DonationEligibilityService.normalize_label(cls_name)
            eligibility_status = DonationEligibilityService.classify_detection(cls_name)
            display_label = DonationEligibilityService.get_display_label(cls_name)
            donation_category = DonationEligibilityService.get_donation_category(cls_name)
            rejection_reason = DonationEligibilityService.get_rejection_reason(cls_name)

            det_id = f"det-{uuid.uuid4().hex[:6]}"
            det_data = {
                "id": det_id,
                "class_id": cls_id,
                "label": display_label,
                "normalized_label": normalized_label,
                "confidence": conf,
                "bbox": {"x1": xyxy[0], "y1": xyxy[1], "x2": xyxy[2], "y2": xyxy[3]},
                "eligibility_status": eligibility_status,
                "donation_category": donation_category,
                "rejection_reason": rejection_reason
            }

            raw_detections.append(det_data)
            if eligibility_status == "DONATABLE":
                donatable_detections.append(det_data)
            else:
                rejected_detections.append(det_data)

        grouped = {}
        for det in donatable_detections:
            name = det["label"]
            if name not in grouped:
                grouped[name] = {"item_name": name, "category": det["donation_category"], "count": 0, "confidences": []}
            grouped[name]["count"] += 1
            grouped[name]["confidences"].append(det["confidence"])

        grouped_items = []
        for name, data in grouped.items():
            avg_conf = sum(data["confidences"]) / len(data["confidences"])
            grouped_items.append({
                "item_name": name,
                "category": data["category"],
                "quantity": data["count"],
                "confidence": avg_conf
            })

        return {
            "image_width": width,
            "image_height": height,
            "raw_detections": raw_detections,
            "donatable_detections": donatable_detections,
            "rejected_detections": rejected_detections,
            "grouped_items": grouped_items,
            "detections": raw_detections
        }
    except Exception as e:
        logger.error(f"Error executing YOLO inference: {e}")
        raise HTTPException(status_code=500, detail="An error occurred on the server during object detection.")

@router.get("/info", response_model=dict)
async def get_detection_info():
    import os
    status_str = "loaded" if yolo_model.yolo_instance is not None else "unavailable"
    model_name = settings.YOLO_MODEL_PATH if settings.YOLO_MODEL_PATH else settings.YOLO_MODEL_NAME
    model_display_name = os.path.basename(model_name) if model_name else "unknown"
    return {
        "model_name": model_display_name,
        "model_family": "YOLO",
        "status": status_str
    }
