from telegram.ext import Updater, CommandHandler
import logging

TOKEN = "8508522002:AAEaTOKOu74bQtoJBxMQLiJLCKYA5zjE7ks"

logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)

def start(update, context):
    update.message.reply_text("Hei! Telegram-boten fungerer 🚀")

def status(update, context):
    update.message.reply_text("Status: Bot kjører ✅")

def main():
    updater = Updater(TOKEN, use_context=True)
    dp = updater.dispatcher

    dp.add_handler(CommandHandler("start", start))
    dp.add_handler(CommandHandler("status", status))

    updater.start_polling()
    updater.idle()

if __name__ == "__main__":
    main()
