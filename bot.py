import telebot
from config import BOT_TOKEN, CHANNEL_ID

bot = telebot.TeleBot(token=BOT_TOKEN)

def post_article(article: dict):
    message = (
        f"📌 *{article['section']}*\n\n"
        f"📰 *{article['title']}*\n\n"
        f"🕒 {article['published']}\n"
        f"🔗 {article['link']}"
    )
    bot.send_message(
        chat_id=CHANNEL_ID,
        text=message,
        parse_mode="Markdown",
    )

def post_all(articles: list):
    if not articles:
        print("No new articles to post.")
        return
    for article in articles:
        post_article(article)
        print(f"✅ Posted: {article['title']}")