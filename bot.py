import os
import asyncio
import threading
import requests
from flask import Flask
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

BOT_TOKEN = os.environ.get("BOT_TOKEN", "9016308622:AAG8CkOYkZPb_SRj9odGvFbgquk4rEt_3xc")

flask_app = Flask(__name__)

@flask_app.route('/')
def home():
    return "Bot tumatakbo na boss!"

def run_flask():
    port = int(os.environ.get("PORT", 10000))
    flask_app.run(host="0.0.0.0", port=port)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Bot tumatakbo na boss! Solana Watchlist Bot.")

async def price(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        r = requests.get("https://api.coingecko.com/api/v3/simple/price?ids=solana&vs_currencies=usd", timeout=10).json()
        await update.message.reply_text(f"SOL Price ngayon: ${r['solana']['usd']}")
    except Exception as e:
        await update.message.reply_text(f"Error: {e}")

def main():
    # ITO YUNG NAG-AYOS NG ERROR SA PYTHON 3.14
    # Gumawa tayo ng event loop bago pa mag-start si Telegram
    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)

    t = threading.Thread(target=run_flask, daemon=True)
    t.start()

    app = Application.builder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("price", price))
    print("Bot tumatakbo na boss...")
    app.run_polling(drop_pending_updates=True)

if __name__ == "__main__":
    main()


9016308622:AAG8CkOYkZPb_SRj9odGvFbgquk4rEt_3xc
