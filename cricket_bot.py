from telegram import Bot
import time
import os
from datetime import datetime

BOT_TOKEN = os.getenv("8591884031:AAGFIxdI5rLsq_qlLBemgO9O1rNbLyHuxIk")
CHANNEL_ID = os.getenv("@_mantraa_predictor__")

bot = Bot(token=BOT_TOKEN)

def post_prediction():
    today = datetime.now().strftime("%d %b %Y")
    message = f"""
🏏 Cricket Prediction 🏏
📅 {today}

Match: Today’s Match
Prediction: Team with better form will win

⚠️ For entertainment only
"""
    bot.send_message(chat_id=CHANNEL_ID, text=message)

print("Bot started...")

last_post_date = None

while True:
    now = datetime.now()

    # Post at 10:00 AM IST (04:30 UTC)
    if now.hour == 4 and now.minute == 30:
        if last_post_date != now.date():
            post_prediction()
            last_post_date = now.date()
            print("Posted prediction")

    time.sleep(30)
