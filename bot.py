import os
import logging
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, ContextTypes, filters

logging.basicConfig(level=logging.INFO)

TOKEN = os.getenv("BOT_TOKEN")


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "💰 Kikos Belanja Bot\n\n"
        "Bot dah aktif!\n\n"
        "Contoh:\n"
        "makan -15 cash\n"
        "petrol -30 atm\n"
        "pindah -20 atm\n"
        "pindah +20 izue"
    )


async def message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text

    await update.message.reply_text(
        f"✅ Saya terima:\n\n{text}"
    )


def main():
    if not TOKEN:
        raise ValueError("BOT_TOKEN belum ditetapkan")

    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, message))

    print("Kikos Belanja Bot sedang berjalan...")
    app.run_polling()


if __name__ == "__main__":
    main()
