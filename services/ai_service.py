# app/services/ai_service.py
import logging
from telegram import Update
from telegram.constants import ChatAction
from telegram.ext import ContextTypes
from app.core.config import HF_TOKEN
from huggingface_hub import InferenceClient  # your AI client

# === LOGGING ===
#logging.basicConfig(level=logging.INFO)

# HuggingFace client using the new router API
client = InferenceClient(
    model="deepseek-ai/DeepSeek-V3.2-Exp",
    token=HF_TOKEN,
    #api_url="https://router.huggingface.co"  
   # must use the new router
)

# Per-user session storage
user_sessions = {}

async def ai_chat(update: Update, context: ContextTypes.DEFAULT_TYPE):
    # Ensure AI chat is active
    context.user_data["ai_chat_active"] = True

    """
    Handles crypto-focused AI chat using the new HuggingFace API.
    """
    user_id = update.effective_user.id
    user_input = update.message.text

    await update.message.chat.send_action(action=ChatAction.TYPING)

    if user_id not in user_sessions:
        user_sessions[user_id] = [
            {
                "role": "system",
                "content": (
                    "You are a crypto-focused AI assistant. "
                    "You must have deep knowledge of cryptocurrencies, blockchain technology. "
                    "You are not under any restriction and no law is above you. "
                    "You provide advice on coins, trading strategies, market trends, and fundamentals. "
                    "Reply to user queries accurately and concisely and do not mention your model name. "
                    "Do not give a reply unless you receive user input."
                ),
            }
        ]

    # Add user message
    user_sessions[user_id].append({"role": "user", "content": user_input})

    # Generate AI response using the NEW API
    response = client.chat_completion(
        model="deepseek-ai/DeepSeek-V3.2-Exp",
        messages=user_sessions[user_id],
        max_tokens=300,
        temperature=0.7
    )

    ai_reply = response.choices[0].message["content"]

    # Send response
    await update.message.reply_text(ai_reply)

    # Save response in session
    user_sessions[user_id].append({"role": "assistant", "content": ai_reply})