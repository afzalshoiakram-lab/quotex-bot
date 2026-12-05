import os
import random
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

TOKEN = os.environ.get("BOT_TOKEN")

# --- 1. Валютаҳои оддӣ ---
PAIRS_NORMAL = [
    "EUR/USD", "GBP/USD", "USD/JPY", "AUD/USD",
    "EUR/GBP", "USD/CAD", "USD/CHF", "NZD/USD",
    "EUR/JPY", "GBP/JPY", "AUD/JPY", "EUR/AUD",
    "GBP/AUD", "EUR/CAD", "AUD/CAD", "GBP/CAD",
    "EUR/CHF", "GBP/CHF", "AUD/CHF", "CAD/CHF",
    "CAD/JPY", "CHF/JPY", "EUR/NZD", "GBP/NZD",
    "AUD/NZD", "NZD/CAD", "NZD/CHF", "NZD/JPY"
]

# --- 2. Валютаҳои OTC ---
PAIRS_OTC = [
    "EUR/USD OTC", "GBP/USD OTC", "USD/JPY OTC",
    "AUD/USD OTC", "EUR/GBP OTC", "USD/CAD OTC",
    "USD/CHF OTC", "NZD/USD OTC", "EUR/JPY OTC",
    "GBP/JPY OTC", "AUD/JPY OTC", "EUR/AUD OTC",
    "GBP/AUD OTC", "EUR/CAD OTC", "AUD/CAD OTC",
    "GBP/CAD OTC", "EUR/CHF OTC", "GBP/CHF OTC",
    "AUD/CHF OTC", "CAD/CHF OTC", "CAD/JPY OTC",
    "CHF/JPY OTC", "EUR/NZD OTC", "GBP/NZD OTC",
    "AUD/NZD OTC", "NZD/CAD OTC", "NZD/CHF OTC",
    "NZD/JPY OTC", "USD/BRL OTC", "USD/INR OTC",
    "USD/TRY OTC"
]

# --- Ҳама якҷоя ---
ALL_PAIRS = PAIRS_NORMAL + PAIRS_OTC

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"Bot is alive!")
    def log_message(self, format, *args):
        return

def keep_alive():
    port = int(os.environ.get("PORT", 10000))
    server = HTTPServer(("0.0.0.0", port), Handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "👋 Салом! Боти Quotex кор мекунад ✅\n\n"
        "/signal - Сигнал 📊\n"
        "/pairs - Ҳамаи валютаҳо 💱\n"
        "/otc - Фақат OTC 💱\n"
        "/normal - Фақат оддӣ 💱"
    )

async def pairs(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = "💱 ҲАМАИ ВАЛЮТАҲО:\n\n" + "\n".join(ALL_PAIRS)
    await update.message.reply_text(text)

async def otc(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = "💱 OTC:\n\n" + "\n".join(PAIRS_OTC)
    await update.message.reply_text(text)

async def normal(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = "💱 Оддӣ:\n\n" + "\n".join(PAIRS_NORMAL)
    await update.message.reply_text(text)

async def signal(update: Update, context: ContextTypes.DEFAULT_TYPE):
    pair = random.choice(ALL_PAIRS)
    direction = random.choice(["🟢 CALL ⬆️", "🔴 PUT ⬇️"])
    await update.message.reply_text(
        f"📊 СИГНАЛ QUOTEX\n\n"
        f"💱 Пара: {pair}\n"
        f"📈 Самт: {direction}\n"
        f"⏰ Вақт: 1 дақиқа"
    )

def main():
    keep_alive()
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("pairs", pairs))
    app.add_handler(CommandHandler("otc", otc))
    app.add_handler(CommandHandler("normal", normal))
    app.add_handler(CommandHandler("signal", signal))
    print("Bot started...")
    app.run_polling()

if __name__ == "__main__":
    main()
