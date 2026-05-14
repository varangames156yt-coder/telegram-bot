import telebot
from telebot import types
import os

TOKEN = "8863423059:AAGfSWEnsQRHj3DgyvJGG3zIheIbQ662tu0"
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)

    markup.add(types.KeyboardButton("Бесплатный урок"))
    markup.add(types.KeyboardButton("Получить структуру для Seedance2"))
    markup.add(types.KeyboardButton("Записаться на обучение"))
    markup.add(types.KeyboardButton("БОНУС"))
    bot.send_message(message.chat.id, "Выбери нужный раздел:", reply_markup=markup)


@bot.message_handler(content_types=['text'])
def handle(message):
    text = message.text.strip()

    if text == "БОНУС":
        bot.send_message(message.chat.id, "В течении 24 часов тебе доступна скидка 2000 рублей по промокоду FERMA24 (поставь + под записью в канале обучения, с тобой свяжется куратор Татьяна, назови ей промокод перед оплатой. На оплату в рассрочку или долями промокод не РАСПРОСТРАНЯЕТСЯ.) ")

    if text == "Бесплатный урок":
        bot.send_message(message.chat.id, "Ссылка на урок: https://t.me/+XtmRoM-Z48o3NzUy")

    elif text == "Получить структуру для Seedance2":
        if os.path.exists("Seedance_2.docx"):
            bot.send_document(message.chat.id, open("Seedance_2.docx", "rb"))
        else:
            bot.send_message(message.chat.id, "Файл не найден")

    elif text == "Записаться на обучение":
        bot.send_message(message.chat.id, "https://t.me/neuroferma")


print("Bot started")
bot.infinity_polling()