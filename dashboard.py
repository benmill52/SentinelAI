import gradio as gr
import json
import os

DB_FILE = "data/events.json"


def load_events():

    # Load saved events from storage
    if not os.path.exists(DB_FILE):
        return []

    try:
        with open(DB_FILE, "r") as f:
            return json.load(f)
    except:
        return []


def get_table():

    events = load_events()

    table = []

    for i, e in enumerate(events):

        table.append([
            i,
            e.get("time"),
            e.get("type"),
            round(e.get("confidence", 0), 2),
            e.get("image")
        ])

    return table


def view_event(event_id):

    events = load_events()

    if not events:
        return None, "No events found"

    if event_id < 0 or event_id >= len(events):
        return None, "Invalid event ID"

    event = events[event_id]

    image = event.get("image")

    info = f"""
Time: {event.get('time')}
Type: {event.get('type')}
Confidence: {event.get('confidence')}
"""

    return image, info


def refresh_table():

    return get_table()


with gr.Blocks(title="SentinelAI CCTV Dashboard") as app:

    gr.Markdown("# SentinelAI CCTV Dashboard")
    gr.Markdown("Real-time Fire & Smoke Event Monitoring System")

    table = gr.Dataframe(
        headers=["ID", "Time", "Type", "Confidence", "Image Path"],
        value=get_table(),
        interactive=False
    )

    with gr.Row():

        event_id = gr.Number(label="Enter Event ID")

        view_btn = gr.Button("View Event")
        refresh_btn = gr.Button("Refresh")

    image_out = gr.Image(label="Event Snapshot")
    info_out = gr.Textbox(label="Event Details")

    view_btn.click(
        fn=view_event,
        inputs=event_id,
        outputs=[image_out, info_out]
    )

    refresh_btn.click(
        fn=refresh_table,
        inputs=[],
        outputs=table
    )


app.launch()