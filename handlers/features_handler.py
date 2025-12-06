from telegram import ReplyKeyboardMarkup, KeyboardButton, Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes
from app.services import user_service



# /features command
async def features(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [
            KeyboardButton("🔎 CoinGecko"),
            KeyboardButton("📊 CoinMarketCap"),
        ],
        [KeyboardButton("📈 Analyze Coin"),
         KeyboardButton("🤖 AI Chatbot")],
         
        [KeyboardButton("Watch coin")]
    ]
    reply_markup = ReplyKeyboardMarkup(keyboard, one_time_keyboard=True,resize_keyboard=True)
    await update.message.reply_text("These are the available features:", reply_markup=reply_markup)
