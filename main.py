import os
import random
import threading
from datetime import datetime, timedelta, timezone
from http.server import BaseHTTPRequestHandler, HTTPServer
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, ContextTypes

TOKEN = os.environ.get("BOT_TOKEN")

PAIRS_NORMAL = [
    "EUR/USD", "GBP/USD", "USD/JPY", "AUD/USD",
    "EUR/GBP", "USD/CAD", "USD/CHF", "NZD/USD",
    "EUR/JPY", "GBP/JPY", "AUD/JPY", "EUR/AUD",
    "GBP/AUD", "EUR/CAD", "AUD/CAD", "GBP/CAD",
    "EUR/CHF", "GBP/CHF", "AUD/CHF", "CAD/CHF",
    "CAD/JPY", "CHF/JPY", "EUR/NZD", "GBP/NZD",
    "AUD/NZD", "NZD/CAD", "NZD/CHF", "NZD/JPY"
]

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

ALL_PAIRS = PAIRS_NORMAL + PAIRS_OTC

def get_menu():
    keyboard = [
        [InlineKeyboardButton("📊 СИГНАЛ ✅", callback_data="signal")],
        [InlineKeyboardButton("💱 Ҳамаи валютаҳо", callback_data="pairs")],
        [InlineKeyboardButton("💱 OTC", callback_data="otc"),
         InlineKeyboardButton("💱 Оддӣ", callback_data="normal")],
    ]
    return InlineKeyboardMarkup(keyboard)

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

def make_signal_text():
    pair = random.choice(ALL_PAIRS)
    direction = random.choice(["🟢 CALL ⬆️", "🔴 PUT ⬇️"])
    tz = timezone(timedelta(hours=5))
    now = datetime.now(tz)
    entry_time = now + timedelta(minutes=1)
    return (
        f"📊 СИГНАЛ QUOTEX\n\n"
        f"💱 Пара: {pair}\n"
        f"📈 Самт: {direction}\n"
        f"⏰ Вақти даромад: {entry_time.strftime('%H:%M:%S')}\n"
        f"⏳ Вақт: 1 дақиқа\n\n"
        f"⚡ Тайёр шав! 1 дақиқа вақт дорӣ!\n"
        f"🕐 Ҳозир соат: {now.strftime('%H:%M:%S')}"
    )

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "👋 Салом! Боти Quotex ✅\n\nТугмаро пахш кун 👇",
        reply_markup=get_menu()
    )

async def pairs_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = "💱 ҲАМАИ ВАЛЮТАҲО:\n\n" + "\n".join(ALL_PAIRS)
    await update.message.reply_text(text, reply_markup=get_menu())

async def otc_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = "💱 OTC:\n\n" + "\n".join(PAIRS_OTC)
    await update.message.reply_text(text, reply_markup=get_menu())

async def normal_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = "💱 Оддӣ:\n\n" + "\n".join(PAIRS_NORMAL)
    await update.message.reply_text(text, reply_markup=get_menu())

async def signal_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(make_signal_text(), reply_markup=get_menu())

async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    data = query.data
    if data == "signal":
        await query.message.reply_text(make_signal_text(), reply_markup=get_menu())
    elif data == "pairs":
        text = "💱 ҲАМАИ ВАЛЮТАҲО:\n\n" + "\n".join(ALL_PAIRS)
        await query.message.reply_text(text, reply_markup=get_menu())
    elif data == "otc":
        text = "💱 OTC:\n\n" + "\n".join(PAIRS_OTC)
        await query.message.reply_text(text, reply_markup=get_menu())
    elif data == "normal":
        text = "💱 Оддӣ:\n\n" + "\n".join(PAIRS_NORMAL)
        await query.message.reply_text(text, reply_markup=get_menu())

def main():
    keep_alive()
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("pairs", pairs_cmd))
    app.add_handler(CommandHandler("otc", otc_cmd))
    app.add_handler(CommandHandler("normal", normal_cmd))
    app.add_handler(CommandHandler("signal", signal_cmd))
    app.add_handler(CallbackQueryHandler(button_handler))
    print("Bot started...")
    app.run_polling()

if __name__ == "__main__":
    main()
