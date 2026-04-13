import os
import re
import requests
from flask import Flask, request
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
TELEGRAM_CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")


def extract_otp(text):
    """מחלץ קוד OTP מהטקסט — מספר בין 4 ל-8 ספרות"""
    match = re.search(r'\b\d{4,8}\b', text)
    return match.group() if match else None


def send_to_telegram(message):
    """שולח הודעה לטלגרם"""
    url = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage"
    payload = {
        "chat_id": TELEGRAM_CHAT_ID,
        "text": message,
        "parse_mode": "HTML"
    }
    try:
        res = requests.post(url, json=payload, timeout=10)
        res.raise_for_status()
        print(f"[✓] נשלח לטלגרם: {message}")
    except Exception as e:
        print(f"[✗] שגיאה בשליחה לטלגרם: {e}")


@app.route("/sms", methods=["POST"])
def receive_sms():
    """מקבל SMS מ-Twilio ומעביר לטלגרם"""
    body = request.form.get("Body", "").strip()
    sender = request.form.get("From", "לא ידוע")

    print(f"[SMS] מ: {sender} | תוכן: {body}")

    otp = extract_otp(body)

    if otp:
        message = (
            f"🔐 <b>קוד אימות חדש</b>\n\n"
            f"📱 מספר שולח: <code>{sender}</code>\n"
            f"🔑 קוד: <b>{otp}</b>\n\n"
            f"📝 הודעה מלאה:\n<i>{body}</i>"
        )
    else:
        message = (
            f"📩 <b>SMS חדש</b>\n\n"
            f"📱 מ: <code>{sender}</code>\n"
            f"💬 {body}"
        )

    send_to_telegram(message)

    # חובה לענות ל-Twilio — תגובה ריקה (לא שולחים SMS בחזרה)
    return '<?xml version="1.0" encoding="UTF-8"?><Response></Response>', 200, {
        "Content-Type": "text/xml"
    }


@app.route("/health", methods=["GET"])
def health():
    return {"status": "ok", "service": "twilio-otp-relay"}, 200


if __name__ == "__main__":
    port = int(os.getenv("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
