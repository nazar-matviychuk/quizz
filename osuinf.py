import telebot
from telebot import types
from ossapi import Ossapi


# Токен Telegram-бота та API ключ osu!
BOT_TOKEN = '8457578901:AAFFkUXB-BOvFw5nVn0BfSjdVTpLsX_YNa8'  # вставте ваш токен
CLIENT_ID = '44335'  # вставте ваш CLIENT_ID
CLIENT_SECRET = 'UxdNTNICGDWlbtnfvEGE4jnqv9xmsxsu0q4KtMBR'  # вставте ваш CLIENT_SECRET

# 🔗 Ініціалізація API
bot = telebot.TeleBot(BOT_TOKEN)
api = Ossapi(CLIENT_ID, CLIENT_SECRET)

# 🧩 Команда /start
@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "Привіт! Надішли мені нікнейм гравця osu!, і я покажу інформацію про нього 🎶")

@bot.message_handler(commands=['button'])
def button_message(message):
    markup=types.ReplyKeyboardMarkup(resize_keyboard=True)
    item1=types.KeyboardButton("Кнопка")
    markup.add(item1)
    bot.send_message(message.chat.id,'Выберите что вам надо',reply_markup=markup)


# 🔍 Отримання інфи про гравця
@bot.message_handler(func=lambda m: True)
def get_user_info(message):
    username = message.text.strip()
    try:
        user = api.user(username)
        info = (
            f"🎮 **{user.username}**\n"
            f"🆔 ID: {user.id}\n"
            f"🌍 Country: {user.country_code}\n"
            f"🏆 Rank: #{user.statistics.global_rank}\n"
            f"⭐ PP: {user.statistics.pp:.2f}\n"
            f"💯 Accuracy: {user.statistics.hit_accuracy:.2f}%\n"
            f"💥 Playcount: {user.statistics.play_count}\n"
        )
        bot.reply_to(message, info, parse_mode='Markdown')
    except Exception as e:
        bot.reply_to(message, f"Не вдалося знайти користувача '{username}'. Перевір нік!\n\n{e}")

# ▶️ Запуск бота
bot.polling(none_stop=True)


