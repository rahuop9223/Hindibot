from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, ContextTypes, filters
from openai import OpenAI

TELEGRAM_BOT_TOKEN = "8443697810:AAH1HCNOdhiYMwyaPU6_rX1qDxnw4zHY7hc"
OPENAI_API_KEY = "AIzaSyCcuRju1-1Pmy165xJZZx4yGax_1kUXYZk"

client = OpenAI(api_key=OPENAI_API_KEY)

async def hindi_bot(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_text = update.message.text
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "तुम केवल हिंदी में उत्तर दो।"},
            {"role": "user", "content": user_text}
        ]
    )
    await update.message.reply_text(response.choices[0].message.content)

app = ApplicationBuilder().token(TELEGRAM_BOT_TOKEN).build()
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, hindi_bot))

print("🤖 Hindi Telegram Bot चालू है...")
app.run_polling()