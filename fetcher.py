import feedparser
import json
import os

SEEN_FILE = "seen.json"

def load_seen():
    if os.path.exists(SEEN_FILE):
        with open(SEEN_FILE) as f:
            return set(json.load(f))
    return set()

def save_seen(seen: set):
    with open(SEEN_FILE, "w") as f:
        json.dump(list(seen), f)

def get_new_articles(rss_feeds: dict) -> list:
    seen = load_seen()
    new_articles = []

    for section, url in rss_feeds.items():
        feed = feedparser.parse(url)
        for entry in feed.entries[:5]:  # grab latest 5 per section
            if entry.link not in seen:
                new_articles.append({
                    "section":   section,
                    "title":     entry.get("title", "No title"),
                    "link":      entry.get("link", ""),
                    "summary":   entry.get("summary", ""),
                    "published": entry.get("published", ""),
                })
                seen.add(entry.link)

    save_seen(seen)
    return new_articles