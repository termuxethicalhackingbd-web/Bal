import os
import requests
from flask import Flask, request

app = Flask(__name__)

TOKEN = os.getenv("BOT_TOKEN")  # Vercel Environment Variable থেকে Bot Token পড়বে
URL = f"https://api.telegram.org/bot{TOKEN}/"

@app.route('/')
def home():
    return "🤖 Telegram Bot is Running Successfully!"

@app.route(f'/{TOKEN}', methods=['POST'])
def respond():
    update = request.get_json()
    if not update or "message" not in update:
        return "ok"

    chat_id = update["message"]["chat"]["id"]
    text = update["message"].get("text", "")

    if text == "/start":
        send_message(chat_id, "Welcome! ✅\nYour bot is live on Vercel!")
    else:
        send_message(chat_id, f"You said: {text}")

    return "ok"

def send_message(chat_id, text):
    url = URL + "sendMessage"
    payload = {"chat_id": chat_id, "text": text}
    requests.post(url, json=payload)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)