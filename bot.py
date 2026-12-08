import os
from dotenv import load_dotenv
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, ContextTypes, filters
from coach import chat

load_dotenv()
TOKEN = os.environ["TELEGRAM_TOKEN"]
MY_CHAT_ID = int(os.environ["MY_CHAT_ID"])

messages = []   # the conversation, kept between Telegram messages

async def on_text(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_chat.id != MY_CHAT_ID:
        return                                  # strangers get nothing
    answer = chat(update.message.text, messages)
    await update.message.reply_text(answer or "(no answer)")

async def reset(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_chat.id != MY_CHAT_ID:
        return
    messages.clear()
    await update.message.reply_text("Memory cleared.")

app = Application.builder().token(TOKEN).build()
app.add_handler(CommandHandler("reset", reset))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, on_text))
app.run_polling()