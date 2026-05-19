API_TOKEN = "8668936896:AAHIEwGB8iQDaoGNhLzS3zFoTRVY9Syj5nc"
from dotenv import load_dotenv
import os

load_dotenv()

BOT_TOKEN = "8668936896:AAHIEwGB8iQDaoGNhLzS3zFoTRVY9Syj5nc"
CHANNEL_ID = "@semicon_new"

#CNA RSS feeds:

RSS_FEEDS = {
    "NVIDIA News":  "https://nvidianews.nvidia.com/releases.xml",
    "NVIDIA Blog":  "https://feeds.feedburner.com/nvidiablog",
    "NVIDIA Dev":   "https://developer.nvidia.com/blog/feed",
    "MICRON": "https://rss.app/rss-feed?keyword=micron&region=US&lang=en",
    "Latest News":	"https://www.channelnewsasia.com/api/v1/rss-outbound-feed?_format=xml"
}