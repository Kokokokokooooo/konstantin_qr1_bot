
# <<<--- НАЧАЛО ФИНАЛЬНОГО КОДА V4 (Приватный Клуб) ---

import telebot
import time

# --- ВАШИ ДАННЫЕ ---
API_TOKEN = '8343846841:AAGuL2iFyZ1zeQYWfU0ux9Lu261hb0Phddw'
# ID твоего канала. Узнать его можно, написав боту @userinfobot и переслав ему любой пост из твоего канала.
# ID будет отрицательным, например: -1001234567890
CHANNEL_ID = -1002851102494 

# <<<--- НАЧАЛО КОДА ДЛЯ bot.py ---

import telebot
from flask import Flask, request
import threading

# --- ВАШИ ДАННЫЕ (ЗАПОЛНИТЬ ОБЯЗАТЕЛЬНО) ---

# Вставь сюда свой API токен от @BotFather
API_TOKEN = '8343846841:AAGuL2iFyZ1zeQYWfU0ux9Lu261hb0Phddw'

# Вставь сюда юзернейм своего бота (например, 'KonstantinQR1_bot')
BOT_USERNAME = 'KonstantinQR1_bot'

# Вставь сюда ПУБЛИЧНЫЙ юзернейм твоего канала БЕЗ @ (например, 'KONSTANTIN_QR1')
CHANNEL_USERNAME = 'KONSTANTIN_QR1'

# --- ТЕКСТ ПРИВЕТСТВИЯ ---
WELCOME_MESSAGE = """
Приветствую, {first_name}. Меня зовут Константин, и я рад видеть тебя здесь. 🤝

Если ты оказался(лась) в этом пространстве, значит, твой внутренний навигатор работает безупречно. Случайности не случайны.

Возможно, ты пришел(ла) сюда, потому что чувствуешь, что живешь не на полную мощность. Как будто едешь на мощном автомобиле, но постоянно на ручном тормозе. Знакомо? 🏎️

Я не буду учить тебя «как правильно жить». Ты и так это знаешь. Глубоко внутри.

Моя задача — помочь тебе услышать твой собственный голос. Найти тот самый «ручник», который мешает. И мягко, без насилия над собой, его отпустить.

Этот канал — не сборник правил. Это — зеркало. В нем ты увидишь свою собственную силу. 🏛️

**С чего начать?**

Не нужно читать всё подряд. Просто пролистай ленту и позволь своему вниманию «зацепиться» за тот заголовок, который откликнется больше всего. Начни с него. Это и будет самый точный ответ на твой самый актуальный внутренний вопрос прямо сейчас.

И знай: ты здесь не один (не одна).

Если в какой-то момент ты почувствуешь, что готов(а) сделать следующий шаг и задать свой главный вопрос не в пустоту, а лично — просто напиши мне.

Я здесь. ⚓
"""

# --- ИНИЦИАЛИЗАЦИЯ СИСТЕМЫ ---
bot = telebot.TeleBot(API_TOKEN)
server = Flask(__name__)

# --- ЯДРО СИСТЕМЫ (Фоновая обработка) ---
def process_update_in_background(update):
    bot.process_new_updates([update])

@server.route('/' + API_TOKEN, methods=['POST'])
def get_message():
    json_string = request.get_data().decode('utf-8')
    update = telebot.types.Update.de_json(json_string)
    threading.Thread(target=process_update_in_background, args=(update,)).start()
    return "!", 200

# --- ЛОГИКА БОТА ---

# Тестовый обработчик для проверки "пульса"
@bot.message_handler(commands=['start'])
def send_start(message):
    bot.reply_to(message, "Я на связи. Система в норме.")

# Основной обработчик приветствия новых участников
@bot.message_handler(content_types=["new_chat_members"])
def send_welcome(message):
    # Проверяем, что событие произошло именно в нашем публичном канале
    if message.chat.username and (message.chat.username.lower() == CHANNEL_USERNAME.lower()):
        for new_member in message.new_chat_members:
            # Проверяем, что новый участник - это не сам бот
            if new_member.username != BOT_USERNAME:
                try:
                    text = WELCOME_MESSAGE.format(first_name=new_member.first_name)
                    bot.send_message(new_member.id, text, parse_mode='Markdown')
                except Exception as e:
                    # Эта строка будет видна в логах на PythonAnywhere, если что-то пойдет не так
                    print(f"Не удалось отправить сообщение пользователю {new_member.id}: {e}")

# <<<--- КОНЕЦ КОДА ДЛЯ bot.py ---