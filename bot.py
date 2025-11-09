import os
from pyrogram import Client, filters
import yt_dlp

BOT_TOKEN = os.getenv("BOT_TOKEN")
API_ID = 2040
API_HASH = "b18441a1ff607332e27b4571e122b0ce"

app = Client("bot", api_id=API_ID, api_hash=API_HASH, bot_token=BOT_TOKEN)

@app.on_message(filters.private & filters.text)
async def download(_, msg):
    link = msg.text.strip()

    if "youtube.com" not in link and "youtu.be" not in link:
        return await msg.reply("فقط لینک یوتیوب بفرست ✅")

    m = await msg.reply("در حال دانلود... ⏳")

    ydl_opts = {
        "format": "mp4",
        "outtmpl": "%(title)s.%(ext)s"
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(link, download=True)
            file_name = ydl.prepare_filename(info)

        await msg.reply_video(video=file_name, caption=info["title"])
        os.remove(file_name)

        await m.delete()

    except Exception as e:
        await m.edit(f"خطا رخ داد ❌\n{e}")

app.run()
