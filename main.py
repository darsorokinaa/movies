# подключение в скрипт билиотеки
from telebot import *
import requests

# токен
token = '8383835624:AAEe7iIOs0FHW0HRY9krf9CljdLvTyAz8UY'
# создание объекта бота в коде (как-будто клон бота
# из телеграмма, но для Питона)
bot = telebot.TeleBot(token)
# адрес базы данных
OMDB_URL = "http://www.omdbapi.com/"
# ключ, полученный при регистрации
KEY = '8bf053b7'

# обработчик команды start (/start)
@bot.message_handler(commands=['start'])
def start(message):
    # команда ниже просто отправляет сообщение
    bot.send_message(message.chat.id, "Привет! Помогу тебе с поиском фильма")

# бот все время проверяет: не пришло ли новое сообщение
bot.polling(none_stop=True)

# функция для получения данных с БД
def search_movie(title):
    # поиск по названию, покаж краткого сюжета
    params = {'apikey': KEY, 't': title, 'plot': 'short'}
    response = requests.get(OMDB_URL, params=params)
    return response.json()

# в ответ на команду /start будет отправлена
# клавиатура с кнопками
@bot.message_handler(commands=['start'])
def start(message):
    # создание клавиатуры (места для кнопок)
    markup = types.InlineKeyboardMarkup()
    # создание кнопок
    # callback_data - функция, которая выполняется при нажатии на кнопку
    btn1 = types.InlineKeyboardButton("🔍 По названию", callback_data="title")
    btn2 = types.InlineKeyboardButton("🎭 По жанру", callback_data="theme")
    btn3 = types.InlineKeyboardButton("🎲 Случайный фильм", callback_data="random")
    btn4 = types.InlineKeyboardButton("⭐ Топ-10 популярных", callback_data="top")
    # прикрепление кнопок к клавиатуре
    markup.add(btn1)
    markup.add(btn2)
    markup.add(btn3)
    markup.add(btn4)
    #  отправка сообщения с клавиатурой
    bot.send_message(message.chat.id, "Привет! Помогу найти тебе фильм! Выбери нужный поиск", reply_markup=markup)

@bot.callback_query_handler(func=lambda call: True)
def callback(call):
    if call.data == 'title':
        title = bot.send_message(call.message.chat.id, 'Введите название фильма')
        bot.register_next_step_handler(title, call.message.chat.id)
        data = search_movie(title)
        text = (
            f"{data.get('Title')} ({data.get('Year')})\n"
            f"⭐️ Рейтинг IMDb: {data.get('imdbRating')}\n"
            f"🎭 Жанр: {data.get('Genre')}\n"
            f"🎬 Режиссёр: {data.get('Director')}\n\n"
            f"{data.get('Plot')}"
        )
        bot.send_message(call.message.chat.id, text)
        bot.send_photo(call.message.chat.id, data.get('Poster'))

    elif call.data == 'theme':
        bot.send_message(call.message.chat.id, 'Ищу фильм по жанру.....')
    elif call.data == 'random':
        bot.send_message(call.message.chat.id, 'Ищу рандомный фильм.....')
    elif call.data == 'top':
        bot.send_message(call.message.chat.id, 'Составляю топ-10 фильмов')