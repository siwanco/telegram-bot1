import os
import telebot
from flask import Flask, request, abort

TOKEN = os.getenv("TELEGRAM_TOKEN")
WEBHOOK_SECRET = os.getenv("WEBHOOK_SECRET", "hook")

bot = telebot.TeleBot(TOKEN)

# یک نمونه دستور ساده (اینجا دستورات خودت رو اضافه کن)
@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "سلام! ربات فعال شد.")

# Flask app
app = Flask(__name__)

@app.get("/")
def index():
    return "OK", 200

@app.post(f"/webhook/{WEBHOOK_SECRET}")
def telegram_webhook():
    if request.headers.get("content-type") == "application/json":
        json_str = request.get_data().decode("utf-8")
        update = telebot.types.Update.de_json(json_str)
        bot.process_new_updates([update])
        return "OK", 200
    abort(403)

if __name__ == "__main__":
    app_url = os.getenv("APP_URL")  # مثل https://mybot.onrender.com
    if app_url:
        bot.remove_webhook()
        bot.set_webhook(url=f"{app_url}/webhook/{WEBHOOK_SECRET}", drop_pending_updates=True)
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 10000)))
