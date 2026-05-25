import json
import os
from datetime import datetime

DB_FILE = "data/events.json"

# Create data folder if it doesn't exist
os.makedirs("data", exist_ok=True)


def load_events():

    # Return empty list if database file doesn't exist
    if not os.path.exists(DB_FILE):
        return []

    try:
        with open(DB_FILE, "r") as f:
            return json.load(f)

    except:
        return []


def save_event(event):

    events = load_events()

    # Add new event
    events.append(event)

    # Save updated events
    with open(DB_FILE, "w") as f:
        json.dump(events, f, indent=4)


def create_event(event_type, confidence, image_path=None):

    return {
        "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "type": event_type,
        "confidence": float(confidence),
        "image": image_path
    }