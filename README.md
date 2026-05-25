# SentinelAI — Real-Time Fire & Smoke Detection System

SentinelAI is an AI-powered surveillance system that detects fire and smoke in real time using a YOLO-based deep learning model. It captures evidence, logs incidents, and sends instant alerts via WhatsApp, Telegram, and email when a threat is detected.

The system is built with a modular Python architecture and uses Gradio as the user interface for interacting with the detection pipeline.


# File Descriptions

## app.py
Main entry point of the application.

- Initializes the system
- Connects all modules together
- Handles request flow from the Gradio interface
- Coordinates detection, decision-making, alerts, and storage

## detector.py
Core AI inference engine.

- Loads the YOLO model (`best.pt`)
- Performs inference on images and video frames
- Detects fire and smoke
- Returns detection results with confidence scores

## agent.py
Decision-making layer of the system.

- Receives detection outputs from detector.py
- Applies logic to reduce false positives
- Uses frame confirmation and cooldown mechanisms
- Triggers alerts only when detection is stable and valid

## alerts.py
Handles all notification services.

- Sends Telegram alerts
- Sends email notifications
- Sends WhatsApp messages using Twilio
- Captures and attaches screenshot evidence
- Prevents duplicate alert spamming

## storage.py
Manages event logging and persistence.

- Stores detection history
- Logs timestamps, event types, and camera/source information
- Maintains incident records for dashboard display

## utils.py
Utility helper functions used across the system.

- Image preprocessing
- Frame resizing
- Confidence threshold filtering
- Shared helper methods for detection pipeline

## dashboard.py
Gradio-based user interface.

- Provides interactive UI for uploading images and videos
- Displays detection results
- Shows alert history and captured evidence
- Acts as the monitoring dashboard for the system

## best.pt
Pre-trained YOLO model.

- Custom-trained fire and smoke detection model
- Used by detector.py for inference
- Core intelligence component of the system

## requirements.txt
Contains all required dependencies:

- ultralytics
- opencv-python
- numpy
- pandas
- gradio
- requests
- twilio

## SentinelAI_yolov12_NOTEBOOK.ipynb
Development and experimentation notebook.

- Model training and testing
- Dataset exploration
- Performance evaluation
- YOLO tuning and validation

# System Workflow

Input (Image / Video via Gradio UI)
        ↓
detector.py (YOLO inference)
        ↓
agent.py (validates detection)
        ↓
alerts.py (sends notifications)
        ↓
storage.py (logs event)
        ↓
dashboard.py (Gradio UI displays results)

# Key Features

- Real-time fire and smoke detection
- Gradio-based interactive interface
- Screenshot capture on detection
- Multi-channel alert system (Telegram, WhatsApp, Email)
- False alarm reduction using confirmation logic
- Event logging and history tracking
- Modular and scalable architecture

# Installation

```bash
git clone https://github.com/benmill52/SentinelAI.git
cd SentinelAI
pip install -r requirements.txt
