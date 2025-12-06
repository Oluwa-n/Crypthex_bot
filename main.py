# app/main.py
from telegram import ReplyKeyboardMarkup, KeyboardButton, Update
from telegram import InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes, CallbackQueryHandler
from app.handlers.start_handler import start
from app.handlers.help_handler import help_command
from app.handlers.features_handler import features
from app.handlers.message_handler import message_router
from app.handlers.button_handler import button, watch_button , ai_button, ai_menu
from app.core.config import BOT_TOKEN

# Run the bot
if __name__ == "__main__":
    app = ApplicationBuilder().token(BOT_TOKEN).build()
    
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CommandHandler("features", features))
    #Add CallbackQueryHandler for inline button callbacks
    app.add_handler(CallbackQueryHandler(ai_button,pattern = "^(start|end)$"))
    app.add_handler(CallbackQueryHandler(watch_button,pattern = "^watch_"))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, message_router))
    
    print("Bot is running...")
    app.run_polling()


