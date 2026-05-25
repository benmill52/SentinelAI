import cv2
from ultralytics import YOLO

model = YOLO("best.pt")  # make sure path is correct

def detect_frame(frame):
    # Run inference
    results = model(frame)

    # Get annotated frame directly from YOLO
    annotated_frame = results[0].plot()

    detections = []

    # Extract detection info
    for box in results[0].boxes:
        confidence = float(box.conf[0])
        class_id = int(box.cls[0])

        class_name = model.names[class_id]

        detections.append({
            "class": class_name,
            "confidence": confidence
        })

    # Determine if anything is detected
    detected = len(detections) > 0
    confidence = max([d["confidence"] for d in detections], default=0.0)

    return {
        "detected": detected,
        "confidence": confidence,
        "detections": detections,
        "frame": annotated_frame
    }