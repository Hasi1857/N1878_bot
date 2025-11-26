import os
import tempfile
from mega import Mega
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ContextTypes, filters

BOT_TOKEN = os.getenv("BOT_TOKEN")
mega = Mega()

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🔥 Mega Stream Bot\n"
        "Send me any mega.nz link and I will fetch the file!"
    )

async def handle_mega(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text.strip()

    if "mega.nz" not in text:
        await update.message.reply_text("❌ Please send a valid mega.nz link.")
        return

    msg = await update.message.reply_text("⬇️ Downloading from Mega...")

    try:
        m = mega.login()

        tmp = tempfile.mkdtemp()
        file_path = m.download_url(text, dest_path=tmp)

        await msg.edit_text("⬆️ Uploading to Telegram...")

        await update.message.reply_document(
            document=open(file_path, "rb"),
            caption="✔ Done!"
        )

        await msg.delete()

    except Exception as e:
        await msg.edit_text(f"❌ Error: {e}")

def main():
    app = ApplicationBuilder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_mega))
    app.run_polling()

if __name__ == "__main__":
    main()