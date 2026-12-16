import os
import json
import instaloader
import asyncio
import re
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes

# --- CONFIGURATION ---
TELEGRAM_BOT_TOKEN = '8772308263:AAH12sPMwzseQcMwGJEnFKMI5w8odcA9s6E'
TELEGRAM_CHAT_ID = '@satya_motivation'  # Default channel to send updates to

# --- INSTAGRAM LOGIN (Recommended for stability) ---
IG_USERNAME = ''  # Your Instagram Username
IG_PASSWORD = ''  # Your Instagram Password

# Database files
BACKUP_DIR = os.path.join(os.path.expanduser("~"), ".ig_tg_bot")
os.makedirs(BACKUP_DIR, exist_ok=True)

ACCOUNTS_FILE = os.path.join(BACKUP_DIR, 'monitored_accounts.json')
PROCESSED_FILE = os.path.join(BACKUP_DIR, 'processed_posts.json')

# Check interval (seconds)
# Higher interval (e.g. 300-600) is safer to avoid blocks
CHECK_INTERVAL = 300 

# --- DATABASE HELPERS ---
def load_json(file_path, default_type=list):
    if os.path.exists(file_path):
        with open(file_path, 'r') as f:
            try:
                data = json.load(f)
                return set(data) if default_type == set else data
            except:
                pass
    return default_type()

def save_json(file_path, data):
    with open(file_path, 'w') as f:
        json.dump(list(data) if isinstance(data, set) else data, f)

def escape_md(text):
    # Basic escape for Markdown V1 underscores
    return text.replace("_", "\\_")

# --- INSTAGRAM LOGIC ---
loader = instaloader.Instaloader(user_agent="Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36")

def login_instagram():
    if IG_USERNAME and IG_PASSWORD:
        try:
            print(f"Logging in to Instagram as {IG_USERNAME}...")
            loader.login(IG_USERNAME, IG_PASSWORD)
            print("Login successful!")
        except Exception as e:
            print(f"Login failed: {e}")
    else:
        print("IG_USERNAME and IG_PASSWORD not set. Using guest access (limited).")

def fetch_ig_profile(username):
    # This runs in a separate thread to avoid blocking the bot
    return instaloader.Profile.from_username(loader.context, username)

async def check_instagram_updates(context: ContextTypes.DEFAULT_TYPE):
    print("Checking Instagram updates...")
    accounts = load_json(ACCOUNTS_FILE, list)
    processed_posts = load_json(PROCESSED_FILE, set)
    loop = asyncio.get_event_loop()
    
    for username in accounts:
        try:
            print(f"Checking {username}...")
            # Use executor to run sync code in a thread
            profile = await loop.run_in_executor(None, fetch_ig_profile, username)
            
            # Use another executor for the generator
            def get_latest_posts(prof):
                latest = []
                try:
                    for p in prof.get_posts():
                        latest.append(p)
                        if len(latest) >= 3: break
                except Exception as e:
                    print(f"Error fetching posts for {prof.username}: {e}")
                return latest

            latest_posts = await loop.run_in_executor(None, get_latest_posts, profile)
            
            for post in latest_posts:
                if post.shortcode not in processed_posts:
                    post_url = f"https://www.instagram.com/reel/{post.shortcode}/" if post.is_video else f"https://www.instagram.com/p/{post.shortcode}/"
                    media_url = post.video_url if post.is_video else post.url
                    caption = post.caption or ""
                    message = f"New post from {escape_md(username)}:\n\n{caption}\n\n🔗 Instagram Link: {post_url}"
                    
                    try:
                        if post.is_video:
                            await context.bot.send_video(chat_id=TELEGRAM_CHAT_ID, video=media_url, caption=message, parse_mode='Markdown')
                        else:
                            await context.bot.send_photo(chat_id=TELEGRAM_CHAT_ID, photo=media_url, caption=message, parse_mode='Markdown')
                        
                        processed_posts.add(post.shortcode)
                        print(f"Sent {post.shortcode} to Telegram")
                    except Exception as e:
                        print(f"Telegram Send Error: {e}")
        except Exception as e:
            print(f"Instagram Fetch Error for {username}: {e}")
            # If 403, maybe wait longer?
            if "403" in str(e):
                print("Wait... Getting 403 from Instagram. This script might need an IG Login.")
            
    save_json(PROCESSED_FILE, processed_posts)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    accounts = load_json(ACCOUNTS_FILE, list)
    accounts_text = "\n".join([f"👤 {escape_md(a)}: [https://www.instagram.com/{a}/](https://www.instagram.com/{a}/)" for a in accounts]) if accounts else "Koi account added nahi hai."
    
    await update.message.reply_text(
        "👋 **Instagram Monitoring Bot [VERSION 2.1]**\n\n"
        "Main aapke favorite Instagram accounts ko monitor karta hoon aur naye videos channel par bhejta hoon.\n\n"
        "**Kaise use karein?**\n"
        "1. Kisi bhi Instagram Profile, Post, ya Reel ka link mujhe bhejein.\n"
        "2. Main automatically account identify karke use monitor list mein add kar dunga.\n"
        "3. Har 10 minute mein main check karunga aur naye videos `@satya_motivation` channel par bhej dunga.\n\n"
        "**Current Monitored Accounts:**\n"
        f"{accounts_text}\n\n"
        "**Commands:**\n"
        "- `/list` : Saare monitored accounts ki list dekhne ke liye.\n"
        "- `/start` : Ye instruction message dekhne ke liye.\n"
        "\n"
        "**Note:** Link sirf bot ke DM mein bhejein, channel mein nahi.",
        parse_mode='Markdown',
        disable_web_page_preview=True
    )

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text
    print(f"Received message: {text}") # Logging for debug
    
    username = None
    loop = asyncio.get_event_loop()
    
    # Check if it's a reel or post
    post_match = re.search(r'instagram\.com/(?:reel|p)/([^/?#& ]+)', text)
    profile_match = re.search(r'instagram\.com/([^/?#& ]+)', text)
    
    try:
        if post_match:
            shortcode = post_match.group(1)
            await update.message.reply_text(f"🔍 Reel/Post detected ({shortcode}). Owner check kar raha hoon...")
            
            # Run blocking call in executor
            def get_owner():
                post = instaloader.Post.from_shortcode(loader.context, shortcode)
                return post.owner_profile.username
                
            username = await loop.run_in_executor(None, get_owner)
            
        elif profile_match:
            candidate = profile_match.group(1)
            if candidate not in ['reel', 'p', 'stories', 'explore']:
                username = candidate
        
        if username:
            accounts = load_json(ACCOUNTS_FILE, list)
            profile_url = f"https://www.instagram.com/{username}/"
            if username not in accounts:
                accounts.append(username)
                save_json(ACCOUNTS_FILE, accounts)
                await update.message.reply_text(f"✅ Owner identified: {escape_md(username)}\n🔗 {profile_url}\nAb main is account ko monitor karunga!", disable_web_page_preview=True)
            else:
                await update.message.reply_text(f"ℹ️ {escape_md(username)} ({profile_url}) pehle se list mein hai.", disable_web_page_preview=True)
        else:
            await update.message.reply_text("❌ Please valid Instagram profile link ya Reel link bhejiye.")
            
    except Exception as e:
        print(f"Link Process Error: {e}")
        error_msg = str(e)
        if "403" in error_msg:
            await update.message.reply_text("⚠️ Instagram guest access block kar raha hai (403). Thodi der baad try karein ya script mein IG_USERNAME set karein.")
        else:
            await update.message.reply_text(f"⚠️ Error: {error_msg}")

async def list_accounts(update: Update, context: ContextTypes.DEFAULT_TYPE):
    accounts = load_json(ACCOUNTS_FILE, list)
    if accounts:
        links = "\n".join([f"👤 {escape_md(a)}: [https://www.instagram.com/{a}/](https://www.instagram.com/{a}/)" for a in accounts])
        await update.message.reply_text(f"📋 Monitored Accounts:\n\n{links}", parse_mode='Markdown', disable_web_page_preview=True)
    else:
        await update.message.reply_text("List khali hai.")

# --- MAIN ---
if __name__ == '__main__':
    print("--- DEBUG INFO ---")
    print(f"Bot Token: {TELEGRAM_BOT_TOKEN[:10]}...")
    print(f"Target Channel: {TELEGRAM_CHAT_ID}")
    print(f"Backup Dir: {BACKUP_DIR}")
    
    # Initial list if empty
    initial_accounts = load_json(ACCOUNTS_FILE, list)
    if not initial_accounts:
        save_json(ACCOUNTS_FILE, ['satya_motivation'])
    print(f"Initial monitored accounts: {load_json(ACCOUNTS_FILE, list)}")

    try:
        print("Starting Application Builder...")
        application = ApplicationBuilder().token(TELEGRAM_BOT_TOKEN).build()
        
        # Login to Instagram once during startup
        login_instagram()
        
        # Handlers
        application.add_handler(CommandHandler("start", start))
        application.add_handler(CommandHandler("list", list_accounts))
        application.add_handler(MessageHandler(filters.TEXT & (~filters.COMMAND), handle_message))
        
        # Background Job
        job_queue = application.job_queue
        if job_queue:
            job_queue.run_repeating(check_instagram_updates, interval=CHECK_INTERVAL, first=10)
            print(f"Background Job Queue started every {CHECK_INTERVAL} seconds.")
        else:
            print("WARNING: JobQueue is not available. Ensure 'python-telegram-bot[job-queue]' is installed.")
        
        print("Bot is now polling... Press Ctrl+C to stop.")
        application.run_polling()
    except Exception as e:
        print(f"CRITICAL ERROR: {e}")
