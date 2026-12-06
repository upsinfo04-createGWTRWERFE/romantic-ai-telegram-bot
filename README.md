# Romantic AI Telegram Bot 💕

An AI-powered Telegram companion built with Python, the OpenAI API, and
python-telegram-bot. It is designed for warm, natural, affectionate
conversations while being transparent that it is an AI.

## Features

- AI-generated conversational replies using OpenAI
- Warm, romantic, and playful conversational style
- Separate in-memory conversation history for each Telegram chat
- `/start` command to welcome users
- `/reset` command to clear the current chat's history
- Typing indicator while a reply is being generated
- Long replies are split into Telegram-friendly message sizes
- API credentials loaded from environment variables

## Project structure

```text
romantic-ai-telegram-bot/
├── bot.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Requirements

- Python 3.10 or newer
- A Telegram bot token from [@BotFather](https://t.me/BotFather)
- An OpenAI API key from the [OpenAI platform](https://platform.openai.com/api-keys)

## Setup

### 1. Clone the repository

```bash
git clone https://github.com/upsinfo04-createGWTRWERFE/romantic-ai-telegram-bot.git
cd romantic-ai-telegram-bot
```

### 2. Create and activate a virtual environment

macOS / Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Windows PowerShell:

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Configure your API keys

Copy the example environment file:

macOS / Linux:

```bash
cp .env.example .env
```

Windows PowerShell:

```powershell
Copy-Item .env.example .env
```

Open `.env` and replace the example values with your own credentials:

```dotenv
TELEGRAM_BOT_TOKEN=your_real_telegram_bot_token
OPENAI_API_KEY=your_real_openai_api_key
```

**Never commit or share your `.env` file.** It is excluded by `.gitignore`.
The `.env.example` file contains placeholders only.

### 5. Run the bot

```bash
python bot.py
```

You should see a log message indicating that the bot is running. Open your
bot in Telegram and send `/start`.

## Telegram commands

| Command | Description |
| --- | --- |
| `/start` | Start the bot and receive a welcome message |
| `/reset` | Clear the conversation history for the current chat |

Send any ordinary text message to chat with the AI.

## Conversation memory

Conversation history is kept separately for each Telegram chat in the bot's
process memory. The bot retains up to 20 recent messages per chat. History is
lost when the bot process restarts, and users can clear it at any time with
`/reset`.

## Security notes

- Keep `.env` private and never commit API keys or bot tokens.
- If a token is accidentally published, revoke or rotate it immediately.
- Do not share credentials in screenshots, logs, or public issue reports.

## Limitations

This project uses Telegram long polling and is intended to run as a continuously
running process. It does not include persistent conversation storage, user
authentication, or deployment configuration.

## Built with

- [Python](https://www.python.org/)
- [python-telegram-bot](https://python-telegram-bot.org/)
- [OpenAI API](https://platform.openai.com/docs/)

---

Made with Python and a little ❤️
