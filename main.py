import os
import random
from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ContextTypes, filters

TOKEN = os.environ.get("BOT_TOKEN")

pairs = ["EUR/USD", "GBP/USD", "USD/JPY", "AUD/USD", "USD/CAD", "USD/CHF", "NZD/USD", "EUR/GBP", "EUR/JPY", "GBP/JPY", "AUD/JPY", "EUR/AUD", "EUR/CAD", "GBP/CAD", "CHF/JPY", "AUD/CAD", "NZD/JPY", "EUR/NZD", "GBP/AUD", "GBP/NZD", "AUD/NZD", "CAD/JPY", "EUR/CHF", "GBP/CHF", "USD/MXN", "USD/ZAR", "USD/TRY", "EUR/USD OTC", "GBP/USD OTC", "USD/JPY OTC", "AUD/USD OTC", "USD/CAD OTC", "USD/CHF OTC", "NZD/USD OTC", "EUR/GBP OTC", "EUR/JPY OTC", "GBP/JPY OTC", "AUD/JPY OTC", "EUR/AUD OTC", "CHF/JPY OTC", "AUD/CAD OTC", "EUR/CAD OTC", "GBP/CAD OTC", "NZD/JPY OTC", "EUR/NZD OTC", "GBP/AUD OTC", "CAD/JPY OTC", "EUR/CHF OTC", "BTC/USD OTC", "ETH/USD OTC", "LTC/USD OTC", "XRP/USD OTC"]

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [["📊 Сигнал гирифтан"]]
    markup = ReplyKeyboardMarkup(keyboard, resize_keyboard=True)
    await update.message.reply_text("👋 Салом! Барои сигнал /signal - ро пахш кун", reply_markup=markup)

async def signal(update: Update, context: ContextTypes.DEFAULT_TYPE):
    pair = random.choice(pairs)
    direction = random.choice(["UP 🟢", "DOWN 🔴"])
    minutes = random.choice([1, 2, 5])
    text = f"📊 SIGNAL\n\nЧуфт: {pair}\nСамт: {direction}\nВақт: {minutes} дақиқа\n\nДар Quotex ҳамин ҷуфтро ёб ва ҳамин самтро пахш кун!"
    await update.message.reply_text(text)

def main():
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("signal", signal))
    app.add_handler(MessageHandler(filters.Regex("Сигнал гирифтан"), signal))
    print("Bot started...")
    app.run_polling()

if __name__ == "__main__":
    main()
