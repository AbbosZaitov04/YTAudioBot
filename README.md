
# YTAudioBot 🎧

A simple yet powerful **Telegram bot** that downloads and converts YouTube videos into **MP3 audio files**.
Built with **Python**, **yt-dlp**, and **FFmpeg**, it’s designed for quick and reliable YouTube-to-MP3 conversions directly through Telegram chat.

---

## Features

*  Download any YouTube video’s audio as **MP3 (192 kbps)**
*  Fast conversion using **yt-dlp + FFmpeg**
*  Automatically deletes temporary files after sending
*  Built using **python-telegram-bot v20+**

---

##  How It Works

1. User sends a YouTube link to the bot
2. The bot validates the link
3. Downloads and converts the video to MP3 format
4. Sends the MP3 file back to the user
5. Deletes the local file to keep the environment clean

---

##  Example Usage

**User:**

```
https://www.youtube.com/watch?v=dQw4w9WgXcQ
```

**Bot:**

```
Downloading the music...
```

*(after a few seconds)*
🎵 *(Bot sends the MP3 file)*

---

##  Requirements

Make sure you have the following installed:

* Python 3.9+
* FFmpeg (with path configured properly)
* yt-dlp
* python-telegram-bot

---

## Installation

1. Clone the repository:

   ```bash
   git clone https://github.com/AbbosZaitov/YTAudioBot.git
   cd YTAudioBot
   ```

2. Install dependencies:

   ```bash
   pip install yt-dlp python-telegram-bot
   ```

3. Update the path to your FFmpeg binary in the code:

   ```python
   'ffmpeg_location': r'D:\YTmix\ffmpeg-master-latest-win64-gpl\bin\ffmpeg.exe'
   ```

4. Replace the bot token with your own in the `main()` function:

   ```python
   token = "YOUR_TELEGRAM_BOT_TOKEN"
   ```

---

##  Run the Bot

```bash
python main.py
```

Then, open your Telegram app and send `/start` to your bot.

---

##  Author

**Abbos Zaitov**
 [GitHub](https://github.com/AbbosZaitov)

