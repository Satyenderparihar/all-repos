# Instagram to Telegram Forwarder Bot 🤖📲

An automated Telegram bot that monitors specified Instagram accounts (Profiles and Reels) and automatically forwards new posts to a Telegram channel. Includes robust background polling with async/await and rate-limit handling.

## Features ✨
- **Auto Forwarding:** Monitors any number of Instagram accounts and forwards their latest 3 posts automatically to your Telegram channel (`@satya_motivation`).
- **Media Support:** Seamlessly downloads and sends both **Photos** and **Videos/Reels**.
- **Dynamic Adds:** Users can simply send an Instagram profile link or Reel link to the bot via DM, and the bot will identify the owner and start monitoring them immediately!
- **Anti-Blocking:** Uses background thread executors so the bot remains responsive while fetching data from Instagram.

## Requirements 📦
- Python 3.10+
- `instaloader`
- `python-telegram-bot[job-queue]`

## How to Run 🚀
1. Install requirements: `pip install instaloader "python-telegram-bot[job-queue]"`
2. Set your Telegram Bot Token in `TELEGRAM_BOT_TOKEN`.
3. Set your target Telegram Channel in `TELEGRAM_CHAT_ID` (e.g., `@satya_motivation`).
4. Run the bot:
   ```bash
   python3 ig_to_tg_bot.py
   ```

## Usage 🛠️
Once the bot is running, go to Telegram and send it a direct message:
- **/start**: Get the welcome message and instructions.
- **/list**: See all the Instagram accounts the bot is currently monitoring.
- **Send a Link**: Send any Instagram profile URL or Reel URL. The bot will extract the username and add it to the watch list!

## Data Storage 🗄️
The bot automatically stores data in `~/.ig_tg_bot/`:
- `monitored_accounts.json`: Tracks which accounts to watch.
- `processed_posts.json`: Ensures it doesn't double-post old videos.

## Recent Fixes ✅
- Solved an issue where blocking network calls froze the async event loop by delegating `instaloader` tasks to isolated thread executors.
- Fixed undefined media URL variables causing silent failures on video delivery.
