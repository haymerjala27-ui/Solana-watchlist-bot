import os
import threading
from flask import Flask
import requests
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

# ILAGAY MO DITO YUNG TOKEN MO GALING KAY @BotFather
BOT_TOKEN = "9016308622:AAH4YYhgxmVubR7MJLtvxJnF6y_kaY7Qpks"

# --- PARA HINDI MATULOG SI RENDER ---
from flask import Flask
import threading
app = Flask(__name__)
@app.route('/')
def home():
    return "Bot tumatakbo na boss!"
threading.Thread(target=lambda: app.run(host='0.0.0.0', port=10000)).start()

def run_flask():
    port = int(os.environ.get("PORT", 10000))
    app.run(host='0.0.0.0', port=port)

# --- MGA COMMANDS NG BOT ---
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Bot tumatakbo na boss! Solana Watchlist Bot.")

async def price(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        r = requests.get("https://api.coingecko.com/api/v3/simple/price?ids=solana&vs_currencies=usd", timeout=10).json()
        sol_price = r['solana']['usd']
        await update.message.reply_text(f"SOL Price ngayon: ${sol_price}")
    except Exception as e:
        await update.message.reply_text(f"Error sa price: {e}")

def main():
    # Patakbuhin si Flask sa ibang thread
    threading.Thread(target=run_flask, daemon=True).start()
    
    # Patakbuhin si Telegram Bot
    app_bot = Application.builder().token(BOT_TOKEN).build()
    app_bot.add_handler(CommandHandler("start", start))
    app_bot.add_handler(CommandHandler("price", price))
    print("Bot tumatakbo na boss...")
    app_bot.run_polling()

if __name__ == "__main__":
    main()
