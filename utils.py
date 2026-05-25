import cv2
import os
from datetime import datetime

# Create folder if it does not exist
def ensure_dir(path):
    # Ensures a directory exists before saving files
    if not os.path.exists(path):
        os.makedirs(path)

# Save image when detection happens
def capture_screenshot(frame):
    # Create data folder for storing alerts
    ensure_dir("data/images")

    # Generate unique filename using timestamp
    filename = datetime.now().strftime("data/images/alert_%Y%m%d_%H%M%S.jpg")

    # Save image to disk
    cv2.imwrite(filename, frame)

    return filename

# Simple logger for events
def log_event(text):
    # Ensure log folder exists
    ensure_dir("data")

    # Append logs to file
    with open("data/events.log", "a") as f:
        f.write(f"{datetime.now()} - {text}\n")