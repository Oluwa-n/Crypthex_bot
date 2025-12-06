from telegram import ReplyKeyboardMarkup, KeyboardButton, Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes
from app.services import user_service


# /help command
async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    msg = (
        "/start - Start the bot\n"
        "/help - Show this message\n"
        "/features - view bot features\n"
    )
    await update.message.reply_text(msg)
