import os
import random
import logging
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, ContextTypes
from dotenv import load_dotenv

load_dotenv()
TOKEN = os.getenv("BOT_TOKEN")

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def keep_alive():
    class H(BaseHTTPRequestHandler):
        def do_GET(self):
            self.send_response(200)
            self.end_headers()
            self.wfile.write(b"Bot is alive")
        def log_message(self, *a):
            pass
    port = int(os.environ.get("PORT", 10000))
    HTTPServer(("0.0.0.0", port), H).serve_forever()

pairs = ["EUR/USD", "GBP/USD", "USD/JPY", "AUD/USD", "USD/CAD", "EUR/GBP", "EUR/JPY", "GBP/JPY", "NZD/USD", "USD/CHF", "EUR/AUD", "GBP/AUD", "AUD/JPY", "EUR/CAD", "BTC/USD", "ETH/USD"]

def get_signal(pair, timeframe):
    direction = random.choice(["UP", "DOWN"])
    confidence = random.randint(70, 95)
    time_str = random.choice(["1 MIN", "2 MIN", "5 MIN"])
    return direction, confidence, time_str

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [[InlineKeyboardButton("📊 Get Signal", callback_data="signal")]]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text("👋 Welcome to Quotex Signal Bot!\n\nChoose a pair and timeframe to get a trading signal.", reply_markup=reply_markup)

async def button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    if query.data == "signal":
        keyboard = [[InlineKeyboardButton(p, callback_data=f"pair_{p}") for p in pairs[:3]]]
        for i in range(3, len(pairs), 3):
            keyboard.append([InlineKeyboardButton(p, callback_data=f"pair_{p}") for p in pairs[i:i+3]])
        await query.edit_message_text("Select a pair:", reply_markup=InlineKeyboardMarkup(keyboard))
    elif query.data.startswith("pair_"):
        pair = query.data.replace("pair_", "")
        keyboard = [[InlineKeyboardButton("1 MIN", callback_data=f"time_{pair}_1"), InlineKeyboardButton("5 MIN", callback_data=f"time_{pair}_5"), InlineKeyboardButton("15 MIN", callback_data=f"time_{pair}_15")]]
        await query.edit_message_text(f"Selected: {pair}\nSelect timeframe:", reply_markup=InlineKeyboardMarkup(keyboard))
    elif query.data.startswith("time_"):
        parts = query.data.replace("time_", "").rsplit("_", 1)
        pair, tf = parts[0], parts[1]
        direction, confidence, time_str = get_signal(pair, tf)
        emoji = "🟢" if direction == "UP" else "🔴"
        text = f"📊 *SIGNAL*\n\nPair: {pair}\nTimeframe: {tf} MIN\nDirection: {emoji} {direction}\nConfidence: {confidence}%\nEntry Time: {time_str}\n\n⚠️ Trade at your own risk!"
        keyboard = [[InlineKeyboardButton("🔄 New Signal", callback_data="signal")]]
        await query.edit_message_text(text, parse_mode="Markdown", reply_markup=InlineKeyboardMarkup(keyboard))

def main():
    threading.Thread(target=keep_alive, daemon=True).start()
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(button))
    print("Bot is running...")
    app.run_polling()

if __name__ == "__main__":
    main()
