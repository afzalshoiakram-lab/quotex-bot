import os
import random
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

TOKEN = os.environ.get("BOT_TOKEN")

pairs = ["EUR/USD", "GBP/USD", "USD/JPY", "AUD/USD", "USD/CAD"]

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("👋 Салом! Барои сигнал /signal - ро пахш кун")

async def signal(update: Update, context: ContextTypes.DEFAULT_TYPE):
    pair = random.choice(pairs)
    direction = random.choice(["UP 🟢", "DOWN 🔴"])
    minutes = random.choice([1, 2, 5])
    text = f"📊 SIGNAL\n\nПара: {pair}\nЙуналиш: {direction}\nВақт: {minutes} мин"
    await update.message.reply_text(text)

def main():
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("signal", signal))
    print("Bot started...")
    app.run_polling()

if __name__ == "__main__":
    main()
