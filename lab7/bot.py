import os
from telebot import TeleBot, types

bot = TeleBot(os.environ['BOT_TOKEN'])
answers = {'Круг': 'S = πr²', 'Квадрат': 'S = a²',
           'Прямоугольник': 'S = ab'}


@bot.message_handler(commands=['start'])
def start(message):
    keyboard = types.ReplyKeyboardMarkup(resize_keyboard=True)
    keyboard.add(*(types.KeyboardButton(name) for name in answers))
    bot.send_message(message.chat.id, 'Выберите фигуру',
                     reply_markup=keyboard)


@bot.message_handler(content_types=['text'])
def formula(message):
    text = answers.get(message.text, 'Выберите фигуру на клавиатуре')
    bot.send_message(message.chat.id, text)


if __name__ == '__main__':
    bot.infinity_polling()
