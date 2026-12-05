import os
import random
import asyncio
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

TOKEN = os.environ.get("BOT_TOKEN")

pairs = ["EUR/USD", "GBP/USD", "USD/JPY", "AUD/USD", "EUR/GBP", "USD/CAD"]

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("👋 Салом! Бот кор мекунад!\n/start - оғоз\n/signal - гирифтани сигнал")

async def signal(update: Update, context: ContextTypes.DEFAULT_TYPE):
    pair = random.choice(pairs)
    direction = random.choice(["UP 🟢", "DOWN 🔴"])
    minutes = random.choice([1, 2, 5])
    text = f"📊 SIGNAL\n\nПара: {pair}\nЙӯналиш: {direction}\nВақт: {minutes} дақиқа"
    await update.message.reply_text(text)

async def main():
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("signal", signal))
    print("Bot started...")
    await app.run_polling()

if __name__ == "__main__":
    asyncio.run(main())
