import os
import logging
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes
from yt_dlp import YoutubeDL

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s", level=logging.INFO
)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(
        "Hello, give me youtube link, i will give  you mp3 format of that."
    )


async def download_audio(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    url = update.message.text

    if "youtube.com" not in url and "youtu.be" not in url:
        await update.message.reply_text("Please give me Youtube Link")
        return

    await update.message.reply_text("Downloading the music")

    # Set up download options
    ydl_opts = {
        "format": "bestaudio/best",
        "postprocessors": [
            {
                "key": "FFmpegExtractAudio",
                "preferredcodec": "mp3",
                "preferredquality": "192",
            }
        ],
        'ffmpeg_location': r'D:\YTmix\ffmpeg-master-latest-win64-gpl\bin\ffmpeg.exe',  # Adjust the path as needed
    }

    try:
        with YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=True)
            filename = ydl.prepare_filename(info).replace(".webm", ".mp3").replace(".m4a", ".mp3")

        await update.message.reply_audio(audio=open(filename, "rb"))
        os.remove(filename) 

        os.remove(filename)
        logging.info(f"Deleted {filename} after sending.")

    except Exception as e:
        logging.error(e)
        await update.message.reply_text("Error Occured")


def main():
    token = "your token here"

    app = Application.builder().token(token).read_timeout(300).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, download_audio))

    print("Bot is running...")
    app.run_polling()


if __name__ == "__main__":
    main()

