# app/handlers/button_handler.py
from telegram import Update
from telegram import InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ContextTypes
from app.api.analysis import coingecko_trending_coins, coinmarketcap_trending_coins
from app.services.analysis_service import format_coin_data, format_cmc_data
from app.services.ai_service import ai_chat  # Only the callable function




#Creating inline keyboard buttons
async def ai_menu(update: Update, context: ContextTypes.DEFAULT_TYPE):    
    keyboard = [
            [InlineKeyboardButton("Start AI Chat", callback_data='start'),
            InlineKeyboardButton("End AI Chat", callback_data='end')],
        ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text("Choose an option:", reply_markup=reply_markup)
    
    
    
#Creating the callback for the AI chat
async def ai_button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    data = query.data

    await query.answer()

    #BEGIN AI CHAT HANDLER
    if data == 'start':
        context.user_data['ai_chat_active'] = True
        await update.callback_query.message.reply_text("🤖 Crypto AI Assistant is online. Type your question:")
    elif data == 'end':
        context.user_data['ai_chat_active'] = False
        await update.callback_query.message.reply_text("🤖 Crypto AI Assistant is offline.")
        
        
        
#Creating iniline keyboard for the watch coin features
async def watch_menu(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("📈 LONG", callback_data="watch_long"),
        InlineKeyboardButton("📉 SHORT", callback_data="watch_short")],
    ]
    markup = InlineKeyboardMarkup(keyboard)

    await update.message.reply_text(
        "📊 Choose your watch direction:",
        reply_markup=markup
    )
    
    
#Creating the callback for the watch CoinGecko
async def watch_button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    data = query.data

    await query.answer()
    
    #Begin its handler
    if data == "watch_long":
        context.user_data["watch_direction"] = "LONG"
        await update.callback_query.message.reply_text("✅ Watching coin for LONG setup. Send the coin symbol now.")

    elif data == "watch_short":
        context.user_data["watch_direction"] = "SHORT"
        await update.callback_query.message.reply_text("✅ Watching coin for SHORT setup. Send the coin symbol now.")
        
        
        
        
        
# Button handler    
async def button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text

    if text == "🔎 CoinGecko":
        data = coingecko_trending_coins()
        if not data:
            await update.message.reply_text("❌ Failed to fetch CoinGecko data.")
            return
        formatted_message = format_coin_data(data)
        await update.message.reply_text(formatted_message, parse_mode="Markdown")

    elif text == "📊 CoinMarketCap":
        data = coinmarketcap_trending_coins()
        if not data:
            await update.message.reply_text("❌ Failed to fetch CMC data.")
            return
        formatted_message = format_cmc_data(data)
        await update.message.reply_text(formatted_message, parse_mode="Markdown")

    elif text == "📈 Analyze Coin":
        await update.message.reply_text("📈 Analyze coin stub here...")

    elif text == "🤖 AI Chatbot":
        await ai_menu(update, context)
    elif text == "Watch coin":
       await watch_menu(update, context)
    else:
        await update.message.reply_text("❌ Unknown option")


