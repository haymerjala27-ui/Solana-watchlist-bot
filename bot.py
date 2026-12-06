import os
import threading
import asyncio
import requests
from flask import Flask
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

BOT_TOKEN = os.environ.get("9075026713:AAGLzi7LTuPa8O_NYhrdMWPrskGpKlp-SdQ")

flask_app = Flask(__name__)

@flask_app.route('/')
def home():
    return "Bot tumatakbo na boss!"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Bot tumatakbo na boss! Solana Watchlist Bot.")

async def price(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        r = requests.get("https://api.coingecko.com/api/v3/simple/price?ids=solana&vs_currencies=usd", timeout=10).json()
        await update.message.reply_text(f"SOL Price ngayon: ${r['solana']['usd']}")
    except Exception as e:
        await update.message.reply_text(f"Error: {e}")

async def run_bot():
    app = Application.builder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("price", price))
    print("Bot tumatakbo na boss...")
    await app.initialize()
    await app.start()
    await app.updater.start_polling(drop_pending_updates=True)
    # Keep alive habang tumatakbo si Flask
    await asyncio.Event().wait()

def run_telegram():
    asyncio.run(run_bot())

if __name__ == "__main__":
    # Telegram sa sariling thread na may sariling loop
    t = threading.Thread(target=run_telegram, daemon=True)
    t.start()
    # Flask sa main thread
    port = int(os.environ.get("PORT", 10000))
    flask_app.run(host="0.0.0.0", port=port)
