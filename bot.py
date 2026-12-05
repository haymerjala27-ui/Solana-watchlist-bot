from flask import Flask
import threading
app = Flask(__name__)
@app.route('/')
def home():
    return "Bot tumatakbo na boss!"
threading.Thread(target=lambda: app.run(host='0.0.0.0', port=10000)).start()
import re
import requests
import time
from datetime import datetime, timedelta
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ContextTypes, filters
from telegram.request import HTTPXRequest

BOT_TOKEN = "9016308622:AAG8CkOYkZPb_SRj9odGvFbgquk4rEt_3xc"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Bot tumatakbo na boss! Send ka ng contract address.")

async def handle_msg(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text.strip()
    # Hanapin ang Solana address sa message
    m = re.search(r"[1-9A-HJ-NP-Za-km-z]{32,44}", text)
    if not m:
        await update.message.reply_text("Hindi ko makita yung contract address boss. Paki-send ulit.")
        return
    address = m.group(0)
    try:
        url = f"https://api.dexscreener.com/latest/dex/tokens/{address}"
        r = requests.get(url, timeout=15)
        data = r.json()
        pairs = data.get("pairs", [])
        if not pairs:
            await update.message.reply_text("Walang pair nakita boss. Baka bagong-bago pa.")
            return
        pair = pairs[0]
        name = pair.get("baseToken", {}).get("name", "Unknown")
        symbol = pair.get("baseToken", {}).get("symbol", "?")
        price = pair.get("priceUsd", "0")
        liquidity = pair.get("liquidity", {}).get("usd", 0)
        msg = f"{name} ({symbol})\n"
        msg += "Pump | New | Fresh\n"
        msg += f"Price: ${price}\n"
        msg += f"Liquidity: ${liquidity}\n"
        msg += f"CA: {address}\n"
        msg += f"https://dexscreener.com/solana/{address}"
        await update.message.reply_text(msg)
    except Exception as e:
        await update.message.reply_text(f"Error boss: {e}")

def main():
    request = HTTPXRequest(proxy="http://proxy.server:3128")
    app = ApplicationBuilder().token(BOT_TOKEN).request(request).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_msg))
    print("Bot tumatakbo na boss...")
    app.run_polling()

if __name__ == "__main__":
    main()
