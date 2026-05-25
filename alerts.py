import requests
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.image import MIMEImage

from config import (
    TELEGRAM_TOKEN,
    CHAT_ID,
    EMAIL_SENDER,
    EMAIL_PASSWORD,
    EMAIL_RECEIVER,
    TWILIO_SID,
    TWILIO_AUTH,
    TWILIO_WHATSAPP_FROM,
    YOUR_WHATSAPP_NUMBER
)

def build_message(analysis):
    return f"""
SENTINEL AI ALERT

Severity: {analysis.get('severity')}
Cause: {analysis.get('cause')}
Action: {analysis.get('action')}
"""

def send_alert(analysis, image_path=None):

    message = build_message(analysis)

    send_telegram(message, image_path)
    send_email(message, image_path)
    send_whatsapp(message)


def send_telegram(message, image_path=None):

    try:
        url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}"

        if image_path:
            with open(image_path, "rb") as img:
                requests.post(
                    url + "/sendPhoto",
                    files={"photo": img},
                    data={"chat_id": CHAT_ID, "caption": message}
                )
        else:
            requests.post(
                url + "/sendMessage",
                data={"chat_id": CHAT_ID, "text": message}
            )

    except Exception as e:
        print("Telegram error:", e)


def send_email(message, image_path=None):

    try:
        msg = MIMEMultipart()
        msg["From"] = EMAIL_SENDER
        msg["To"] = EMAIL_RECEIVER
        msg["Subject"] = "SENTINEL AI ALERT"

        # Attach text
        msg.attach(MIMEText(message, "plain"))

        # Attach image if available
        if image_path:
            with open(image_path, "rb") as img:
                img_data = img.read()

                image = MIMEImage(img_data)
                image.add_header(
                    "Content-Disposition",
                    "attachment",
                    filename="alert.jpg"
                )
                msg.attach(image)

        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        server.login(EMAIL_SENDER, EMAIL_PASSWORD)
        server.sendmail(EMAIL_SENDER, EMAIL_RECEIVER, msg.as_string())
        server.quit()

    except Exception as e:
        print("Email error:", e)


def send_whatsapp(message):

    try:
        from twilio.rest import Client

        client = Client(TWILIO_SID, TWILIO_AUTH)

        client.messages.create(
            body=message,
            from_=f"whatsapp:{TWILIO_WHATSAPP_FROM}",
            to=f"whatsapp:{YOUR_WHATSAPP_NUMBER}"
        )

    except Exception as e:
        print("WhatsApp error:", e)