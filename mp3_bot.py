"""MP3-only Telegram bot entry point."""

from bahez import main

WELCOME_TEXT = """🎵 Welcome to Bahez MP3 Downloader!
👋 Hello! I’m your personal music downloader bot.

📥 How to use: Simply send me a music or video link, and I’ll convert it into an MP3 audio file and send it directly to you.

⚡ Fast • Easy • High Quality
━━━━━━━━━━━━━━
🎵 بەخێربێیت بۆ Bahez MP3 Downloader!
👋 سڵاو! من بۆتی تایبەتی داگرتنی گۆرانی و دەنگم.

📥 چۆن بەکارم بهێنیت؟
تەنها لینکی گۆرانی یان ڤیدیۆکە بنێرە، من دەیکەمە فایلێکی MP3 و ڕاستەوخۆ بۆتی دەنێرم. 🎧

⚡ خێرا • ئاسان • کوالێتی بەرز
━━━━━━━━━━━━━━
❤️ Enjoy Your Music!
Created by Bahez Haje"""


if __name__ == "__main__":
    main(mode="mp3", welcome_text=WELCOME_TEXT)
