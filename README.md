# Bahez Download Bots

Two Telegram bots share this repository: a video downloader and a separate MP3 downloader.

## Separate Telegram bots

- `video_bot.py` runs the video downloader. Send it a supported video link.
- `mp3_bot.py` runs the MP3 downloader. Use `/mp3 <link>`.

Deploy them as separate Railway services with start commands `python video_bot.py`
and `python mp3_bot.py`. Give each service its own `TOKEN` from a different
Telegram bot created with BotFather. Two polling services cannot share one token.

## Railway variables

Required for each service:

- `TOKEN`: that service's Telegram BotFather token.

Optional:

- `OWNER_ID`: Numeric Telegram user ID for admin commands (defaults to `0`).
- `REQUIRED_CHANNEL`: Channel username, such as `@YourChannel`.
- `SPONSOR_TEXT`: Message sent after a successful video download.
- `ERROR_GROUP_ID`: Private Telegram group/chat that receives download errors.
- `FREE_DAILY_LIMIT`: Defaults to `20`.
- `VIP_DAILY_LIMIT`: Defaults to `9999`.
- `YOUTUBE_COOKIES_TEXT` or `YOUTUBE_COOKIES_B64`: Fresh YouTube cookies stored as a Railway secret.
- `INSTAGRAM_COOKIES_TEXT` or `INSTAGRAM_COOKIES_B64`: Fresh Instagram cookies stored as a Railway secret.
- `DB_PATH`: Set to `/data/bot.db` when using a Railway Volume mounted at `/data`.

Never commit tokens or cookie files. If a cookie was committed publicly, log out that account from all sessions before generating a fresh cookie value.

## Railway persistence

Mount a Railway Volume at `/data`, then set `DB_PATH=/data/bot.db`. Without a volume, user data and download counts may be lost after redeployment.

## Build

Use the Nixpacks builder. `nixpacks.toml` installs `ffmpeg`, which the MP3 bot needs to convert audio.
