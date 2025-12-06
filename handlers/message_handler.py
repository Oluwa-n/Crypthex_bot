# app/handlers/message_handler.py
from telegram import Update
from telegram.ext import ContextTypes
from app.services.ai_service import ai_chat
from app.handlers.button_handler import button

async def message_router(update: Update, context: ContextTypes.DEFAULT_TYPE):

    # If user is in AI chat mode fucking send everything to AI
    if context.user_data.get("ai_chat_active"):
        return await ai_chat(update, context)

    # Otherwise keep as button handler
    return await button(update, context)
