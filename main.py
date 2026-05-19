# from config import API_TOKEN
# import telebot

# bot = telebot.TeleBot(token = API_TOKEN)

# # @bot.message_handler(commands = ['start']) 

# #If you ask the bot in telegram to "start", then it will return this function down here:

# # def welcome(message):
# #     welcome_text = f'Hi {message.from_user.first_name}! Welcome to the Bot!'
# #     bot.send_message(message.chat.id, welcome_text)

# #This block define the decorator and function that reply to any message sent:
# # @bot.message_handler(func = lambda message: True)   #Retrieve message
# # def reply_function(message):
# #     bot.reply_to(message, text = "Your message is replied!")

# # @bot.message_handler(content_types= ['audio', 'document'])
# # def handle_audio_doc(message):
# #     if message.audio:
# #         bot.reply_to(message, "This is an audio file")
# #     elif message.document:
# #         bot.reply_to(message, "This is a document")

# # @bot.message_handler(regexp = "2024")   
# # #To filter out different pattern. For example, here it returns any message contains "2024" 
# # def handle_message(message):
# #     bot.reply_to(message, "This message contains 2024")


# # @bot.message_handler(func = lambda m: m.document.mime_type == 'text/plain', content_types = ['document'] ) 
# # #Filer out any text file
# # def handle_text_doc(message):
# #     bot.reply_to(message, "This is a text file.")


# # Lec 4
# # @bot.message_handler(commands = ['start'])
# # def start_message(message):
# #     bot.send_message(message.chat.id, "Please enter your name:")
# #     bot.register_next_step_handler(message, process_name)
    

# # def process_name(message):
# #     name = message.text
# #     bot.send_message(message.chat.id, f"Hello {name}! \n How old are you?")
# #     bot.register_next_step_handler(message, process_age)

# # def process_age(message):
# #     age = message.text
# #     bot.send_message(message.chat.id, f'You are {age} years old. Thank you!')


# # Lec 5: Broadcast to all users:
# user_id = []

# # @bot.message_handler(commands=['start'])
# # def welcome(message):
# #     bot.send_message(message.chat.id, "Welcome to semicon news bot!")
# #     if message.chat.id not in user_id:
# #         user_id.append(message.chat.id)


# # @bot.message_handler(commands = ["updates"])
# # def send_update(message):
# #     for id in user_id:
# #         bot.send_message(id, "NVIDIA is hiring")


# #Lec 6: Create buttons:

# # from telebot.types import InlineKeyboardButton, InlineKeyboardMarkup

# # button1 = InlineKeyboardButton(text = "Get the latest news!!", callback_data = "btn1")
# # button2 = InlineKeyboardButton(text = "Your internship alerts", callback_data = "btn2")

# # inline_keyboard = InlineKeyboardMarkup(row_width = 2 ) #two button in each row
# # inline_keyboard.add(button1,button2)


# # @bot.message_handler(commands = ['start'])
# # def send_welcome(message):
# #     bot.send_message(message.chat.id, "Welcome to the bot! We have some action for you below:", 
# #                      reply_markup=inline_keyboard ) #The buttons are included in the response


# # #Callback handle to add function to the buttons:
# # @bot.callback_query_handler(func= lambda call: True)
# # def check_button(call):
# #     if call.data ==     "btn1":     #btn1 is pressed
# #         bot.answer_callback_query(call.id, "Currently there is no news yet 💔", show_alert= True)
# #     elif call.data == "btn2":
# #         bot.answer_callback_query(call.id, "You can't have a job bruhhh", show_alert = True )

# #Lec 7: Button create, reply to keyboard:

# # from telebot.types import ReplyKeyboardMarkup

# # reply_keyboard = ReplyKeyboardMarkup(resize_keyboard = True, one_time_keyboard=False)
# # reply_keyboard.add("Button1", "Button2")

# # @bot.message_handler(commands=['start'])
# # def send_welcome(message):
# #     bot.reply_to(message, "check the following keyboard", reply_markup = reply_keyboard)

# # @bot.message_handler(func = lambda message: True)
# # def check_button(message):
# #     if message.text == "Button1":
# #         bot.reply_to(message, "button1 is pressed")
# #     elif message.text == "Button2":
# #         bot.reply_to(message, "button2 is pressed")       
# #     else:
# #         bot.reply_to(message, f"Your message is : <b>{message.text}</b>", parse_mode = "HTML" )

# #Lecture 9: database management:

# from telebot.types import KeyboardButton, ReplyKeyboardMarkup
# import sqlite3

# keyboard = ReplyKeyboardMarkup(resize_keyboard=True, row_width=1)
# button = KeyboardButton(text = "Send information", request_contact=True)

# keyboard.add(button)

# @bot.message_handler(commands=["start"])
# def send_welcome(message):
#     bot.send_message(message.chat.id, text = "Welcome!", reply_markup=keyboard)



# with sqlite3.connect('user.db') as connection:
#     cursor = connection.cursor()
#     create_table_query = """
#         CREATE TABLE IF NOT EXISTS users(
#             id integer primary key,
#             first_name text,
#             last_name text,
#             phone_number text
#         );
#     """

#     cursor.execute(create_table_query)


# @bot.message_handler(content_types=['contact'])
# def contact(message):
#     # bot.send_message(message.chat.id, text = f"{message.contact}")
#     with sqlite3.connect('user.db') as connection:
#         cursor = connection.cursor()
#         inser_data_query = """
#             INSERT INTO users (id, first_name, last_name, phone_number)
#             VALUES(?,?,?,?)

#         """
#         data = (
#             message.contact.user_id,
#             f'{message.contact.first_name}',
#             f'{message.contact.last_name}',
#             f'{message.contact.phone_number}'
#         )
#         cursor.execute(inser_data_query, data)
# bot.polling()


# import telebot
# from newsapi import NewsApiClient

# tg_token = '8668936896:AAHIEwGB8iQDaoGNhLzS3zFoTRVY9Syj5nc'

# newsapi_key = '55ce46baa65045cd9cc309d70e6cabd8'

# bot = telebot.TeleBot(tg_token)
# newsapi = NewsApiClient(api_key=newsapi_key)


# def get_top_news(country):
#     try:
#         top_headlines = newsapi.get_top_headlines(country=country, page_size=5)
#         articles = top_headlines.get('articles', [])
#         if not articles:
#             return ["No news articles found for this country"]

#         news_list = []
#         for article in articles:
#             title = article.get('title', "No title")
#             url = article.get('url', '')
#             news_list.append(f"{title}\n{url}\n")

#         return news_list
#     except Exception as e:
#         return [f"An error occured{str(e)}"]


# @bot.message_handler(commands=['start'])
# def send_welcome(message):
#     bot.reply_to(message, "Welcome. Send me a country code and I will find news for it.")


# @bot.message_handler(func=lambda message: True)
# def handle_message(message):
#     country_code = message.text.strip().lower()
#     news = get_top_news(country_code)
#     bot.reply_to(message, "\n".join(news))


# bot.polling(none_stop=True)


import schedule
import time
from config import RSS_FEEDS
from fetcher import get_new_articles
from bot import post_all

def job():
    print("🔍 Fetching new articles from CNA...")
    articles = get_new_articles(RSS_FEEDS)
    post_all(articles)
    print("✅ Done.\n")

# Run once immediately on startup
job()

# Then repeat daily at 8:00 AM
schedule.every().day.at("08:00").do(job)

print("🕐 Bot is running... Press Ctrl+C to stop.")
while True:
    schedule.run_pending()
    time.sleep(60)