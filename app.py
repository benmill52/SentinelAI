import cv2
import time
import threading

from detector import detect_frame
from alerts import send_alert
from agent import analyze_event
from utils import capture_screenshot
from config import CONFIDENCE_THRESHOLD

from storage import create_event, save_event

# ---------------- SETTINGS ----------------
ALERT_DELAY = 5
COOLDOWN = 5  # time between separate events

# ---------------- STATE ----------------
detection_start_time = None
last_event_time = 0

cap = cv2.VideoCapture(0)

cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

print("SentinelAI running... press q to quit")


def trigger_alert(analysis, img_path):
    send_alert(analysis, img_path)


while True:
    ret, frame = cap.read()
    if not ret:
        break

    raw_frame = frame.copy()

    result = detect_frame(frame)
    frame = result["frame"]

    detected = result["detected"]
    confidence = result["confidence"]

    cv2.putText(
        frame,
        f"Detected: {detected} | Confidence: {confidence:.2f}",
        (20, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        (0, 255, 0),
        2
    )

    current_time = time.time()

    # ---------------- DETECTION ACTIVE ----------------
    if detected and confidence >= CONFIDENCE_THRESHOLD:

        if detection_start_time is None:
            detection_start_time = current_time

        elapsed = current_time - detection_start_time

        cv2.putText(
            frame,
            f"Stability: {elapsed:.1f}s",
            (20, 80),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (0, 0, 255),
            2
        )

        # ---------------- TRIGGER CONDITION ----------------
        if (
            elapsed >= ALERT_DELAY and
            (current_time - last_event_time) >= COOLDOWN
        ):

            last_event_time = current_time

            # screenshot
            img_path = capture_screenshot(raw_frame)

            # AI analysis
            analysis = analyze_event(result, img_path)

            # save event to storage
            event = create_event(
                event_type="fire/smoke",
                confidence=confidence,
                image_path=img_path
            )
            save_event(event)

            # send alerts in background
            threading.Thread(
                target=trigger_alert,
                args=(analysis, img_path),
                daemon=True
            ).start()

    else:
        detection_start_time = None

    cv2.imshow("SentinelAI", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()