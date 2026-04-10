import logging
from telegram import Update
from telegram.ext import ApplicationBuilder, ContextTypes, MessageHandler, filters
from groq import Groq

# Твои данные
GROQ_API_KEY = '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'
TELEGRAM_TOKEN = '8793469965:AAHHE86zg_htO8K1-HfA1yfY-2pZi0e33bg'

# Настройка Groq
client = Groq(api_key=GROQ_API_KEY)

# Промпт для английского сленга и дерзости
SYSTEM_PROMPT = (
    "You are a chill guy, talking to a friend on Discord. Keep it super short and lazy. "
    "Use modern internet slang like 'idk', 'rn', 'fr', 'no cap', 'ong', 'af'. "
    "Lowercase only. Use swear words occasionally but naturally, like you're just vibing. "
    "Don't act like a gangster, just be a regular bored dude. "
    "Reply ONLY in English, and keep answers under 10-15 words."
)

# Настройка логов (чтобы видеть ошибки)
logging.basicConfig(format='%(asctime)s - %(name)s - %(levelname)s - %(message)s', level=logging.INFO)

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_text = update.message.text
    
    try:
        # Запрос к Groq
        completion = client.chat.completions.create(
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": user_text}
            ],
            model="llama-3.3-70b-versatile",
            temperature=1.2,
            max_tokens=150
        )
        
        response = completion.choices[0].message.content
        await update.message.reply_text(response)
        
    except Exception as e:
        logging.error(f"Groq Error: {e}")
        await update.message.reply_text("My brain just glitched, ask again.")

if __name__ == '__main__':
    application = ApplicationBuilder().token(TELEGRAM_TOKEN).build()
    
    # Обработка всех текстовых сообщений
    message_handler = MessageHandler(filters.TEXT & (~filters.COMMAND), handle_message)
    application.add_handler(message_handler)
    
    print("Бот на базе PTB погнал...")
    application.run_polling()
