import os
from math import isfinite
from telebot import TeleBot

bot = TeleBot(os.environ['BOT_TOKEN'], threaded=False)
WIDTH, HEIGHT, CONFIRM = range(3)
sessions = {}


@bot.message_handler(content_types=['text'])
def calculate(message):
    chat = message.chat.id
    key = (chat, message.from_user.id)
    text = message.text.strip().lower()
    state, width, height = sessions.get(key, (WIDTH, None, None))
    if text == '/start':
        sessions[key] = (WIDTH, None, None)
        reply = 'Введите ширину'
    elif state == CONFIRM:
        if text in ('да', 'нет'):
            reply = 'Площадь: {:g}'.format(width * height)
            if text == 'нет':
                reply = 'Расчёт отменён'
            sessions.pop(key, None)
            reply += '. Введите ширину'
        else:
            reply = 'Ответьте да или нет'
    else:
        try:
            value = float(text.replace(',', '.'))
            if not isfinite(value) or value <= 0:
                raise ValueError
        except ValueError:
            reply = 'Введите положительное число'
        else:
            if state == WIDTH:
                sessions[key] = (HEIGHT, value, None)
                reply = 'Введите высоту'
            else:
                sessions[key] = (CONFIRM, width, value)
                reply = f'Вычислить площадь {width:g} × {value:g}? Да/нет'
    bot.send_message(chat, reply)


if __name__ == '__main__':
    bot.infinity_polling()
