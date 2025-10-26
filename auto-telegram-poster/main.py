import os
import json
import feedparser
from datetime import datetime
from telegram import Bot

BOT_TOKEN = os.getenv("8304736237:AAGB0tC3jsI6jiPsnep5sINXdb_nsUc6Ol4")

def load_channels():
    with open("channels.json", "r", encoding="utf-8") as f:
        return json.load(f)

def get_latest_news(rss_urls, max_items=3):
    posts = []
    for url in rss_urls:
        feed = feedparser.parse(url)
        for entry in feed.entries[:max_items]:
            title = entry.get("title", "Без заголовка")
            link = entry.get("link", "")
            posts.append(f"• <b>{title}</b>\n{link}")
    return posts

def make_post(channel):
    news_items = get_latest_news(channel["sources"])
    if not news_items:
        return "Сегодня нет новостей."
    date = datetime.now().strftime("%d.%m.%Y")
    joined_news = "\n\n".join(news_items)
    text = f"🗓 {date}\n\n{channel['intro']}\n\n{joined_news}\n\n{channel['hashtags']}"
    return text[:4000]

def main():
    if not BOT_TOKEN:
        print("❌ TELEGRAM_BOT_TOKEN не найден.")
        return
    bot = Bot(token=BOT_TOKEN)
    channels = load_channels()
    for ch in channels:
        try:
            post_text = make_post(ch)
            bot.send_message(chat_id=ch["chat_id"], text=post_text, parse_mode="HTML")
            print(f"✅ Опубликовано в {ch['chat_id']}")
        except Exception as e:
            print(f"⚠️ Ошибка при публикации в {ch['chat_id']}: {e}")

if name == "main":
    main()