from telegram import ReplyKeyboardMarkup, KeyboardButton, Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes
from app.services import user_service


# /start command
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    first_name = update.effective_user.first_name
    user_service.create_user(user_id, first_name)  # Auto-register user
    await update.message.reply_text(
        f"🚀 Welcome {first_name}!\n Use /help to see commands."
    )