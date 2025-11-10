from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, filters, ContextTypes
import os
import urllib.parse

BOT_TOKEN = os.getenv("BOT_TOKEN")
BASE_URL = "https://filmyfli.fun/site-search.html?to-search="

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.message.text.strip()
    if not query:
        await update.message.reply_text("❌ Please type a movie name.")
        return

    encoded_query = urllib.parse.quote_plus(query)
    search_link = f"{BASE_URL}{encoded_query}"

    reply_text = f"🎬 **Movie Search Result:** [{query}]({search_link})\n\n🔗 Tap to open 👆"
    await update.message.reply_markdown(reply_text)

def main():
    app = ApplicationBuilder().token(BOT_TOKEN).build()
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    print("✅ Movie Search Bot is running...")
    app.run_polling()

if __name__ == "__main__":
    main()
