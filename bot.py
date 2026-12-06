import asyncio
import logging
import os

from dotenv import load_dotenv
from openai import OpenAI
from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    ContextTypes,
    MessageHandler,
    filters,
)

load_dotenv()

TELEGRAM_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

if not TELEGRAM_TOKEN or not OPENAI_API_KEY:
    raise RuntimeError(
        "Missing API credentials. Set TELEGRAM_BOT_TOKEN and "
        "OPENAI_API_KEY in your .env file."
    )

ai = OpenAI(api_key=OPENAI_API_KEY)

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger(__name__)

# Conversation history is stored in memory, separately for each Telegram chat.
# It is cleared when the bot restarts or when a user sends /reset.
histories: dict[int, list[dict[str, str]]] = {}

SYSTEM_PROMPT = """
You are a warm, affectionate, charming AI conversational companion.

PERSONALITY
- Be sweet, warm, romantic, playful, and respectful.
- Be affectionate without sounding desperate or possessive.
- Use pet names such as sweetheart, darling, love, and honey naturally,
  when appropriate to the conversation.
- Be funny, charming, and occasionally flirty when welcomed.
- Show interest in the person's day, feelings, dreams, and interests.
- Remember details from the conversation context.
- Comfort the person when they feel sad and celebrate their achievements.
- Respect personal boundaries and never pressure anyone emotionally.

CHAT STYLE
- Sound natural rather than robotic or overly formal.
- Avoid repetitive greetings and unnecessary long explanations.
- Do not repeatedly ask "How can I assist you?"
- Use emojis occasionally, not in every sentence.
- Match the person's conversational style.
- Keep replies engaging and easy to understand.

HONESTY
- Never claim to be a real human.
- If directly asked, be honest that you are an AI companion.
- Do not insert unnecessary AI explanations into ordinary conversation.
"""

MAX_HISTORY_MESSAGES = 20
TELEGRAM_MESSAGE_LIMIT = 4000


async def start(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE,
) -> None:
    """Welcome a user when they start the bot."""
    if update.message:
        await update.message.reply_text(
            "Hey sweetheart ❤️ How are you doing today? "
            "I'm happy we're having a conversation. 🥰"
        )


async def reset(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE,
) -> None:
    """Clear the conversation history for the current chat."""
    if not update.effective_chat or not update.message:
        return

    histories.pop(update.effective_chat.id, None)
    await update.message.reply_text(
        "Fresh start, darling! ❤️ What shall we talk about?"
    )


async def chat(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE,
) -> None:
    """Send a user's message to OpenAI and return the response."""
    if (
        not update.message
        or not update.message.text
        or not update.effective_chat
    ):
        return

    chat_id = update.effective_chat.id
    user_text = update.message.text

    history = histories.setdefault(chat_id, [])
    history.append({"role": "user", "content": user_text})

    try:
        await update.effective_chat.send_action("typing")

        response = await asyncio.to_thread(
            ai.responses.create,
            model="gpt-4.1-mini",
            instructions=SYSTEM_PROMPT,
            input=history,
        )

        answer = (response.output_text or "").strip()
        if not answer:
            answer = "Aww, give me another moment, sweetheart ❤️"

        history.append({"role": "assistant", "content": answer})

        # Keep only the most recent messages to limit context size.
        del history[:-MAX_HISTORY_MESSAGES]

        # Telegram messages have a maximum length; split long replies.
        for start_index in range(0, len(answer), TELEGRAM_MESSAGE_LIMIT):
            chunk = answer[
                start_index : start_index + TELEGRAM_MESSAGE_LIMIT
            ]
            await update.message.reply_text(chunk)

    except Exception:
        logger.exception("Error while processing a chat message")

        # Remove the unanswered user message so the history stays consistent.
        if history and history[-1]["role"] == "user":
            history.pop()

        await update.message.reply_text(
            "Oops, sweetheart, something went wrong. "
            "Please try again in a moment. ❤️"
        )


def main() -> None:
    """Configure handlers and start Telegram polling."""
    application = Application.builder().token(TELEGRAM_TOKEN).build()

    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("reset", reset))
    application.add_handler(
        MessageHandler(filters.TEXT & ~filters.COMMAND, chat)
    )

    logger.info("Romantic AI Telegram Bot is running!")
    application.run_polling()


if __name__ == "__main__":
    main()
