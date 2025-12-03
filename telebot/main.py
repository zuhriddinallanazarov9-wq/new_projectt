import  telebot
from telebot.types import Message

TOKEN = "7929494853:AAFpnhGiauDyHhpKc1BssUPsmayD7BXdojk"
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=["start"])
def reaction_start(message):
    chat_id = message.chat.id
    first_name = message.from_user.first_name
    bot.send_message(chat_id, f"Assalomu alekom {first_name} bizning botimizga hush kelibsiz🤖")

@bot.message_handler(func= lambda message: message.text == "kimsan")
def commands(message: Message):
    chat_id = message.chat.id
    bot.send_message(chat_id, "Men oddiy soz qaytaruvchi botman sizga qanday yordam bera olaman")

@bot.message_handler(func= lambda message: message.text == "menga kino kerak")
def commands(message: Message):
    chat_id = message.chat.id
    bot.send_message(chat_id, "Sizga qanday kino kerak")

@bot.message_handler(func= lambda message: message.text == "/group")
def commands(message: Message):
    chat_id = message.chat.id
    bot.send_message(chat_id, "t.me/Kinolar_olami_group")

@bot.message_handler(func= lambda message: message.text == "barcha kinolar")
def commands(message: Message):
    chat_id = message.chat.id
    bot.send_message(chat_id, "Venom 3  O'rgimchak odam   Titanik")


@bot.message_handler(func= lambda message: message.text == "99")
def commands(message: Message):
    chat_id = message.chat.id
    bot.send_message(chat_id, "Venom 3")


@bot.message_handler(func= lambda message: message.text == "1111")
def commands(message: Message):
    chat_id = message.chat.id
    bot.send_message(chat_id, "o'rgimchak odam")


@bot.message_handler(func= lambda message: message.text == "100")
def commands(message: Message):
    chat_id = message.chat.id
    bot.send_message(chat_id, "Titanik")


@bot.message_handler(func= lambda message: message.text == "salom")
def commands(message: Message):
    chat_id = message.chat.id
    bot.send_message(chat_id, "salom ahvollaringiz qalay😊")

@bot.message_handler(func= lambda message: message.text == "/admin")
def commands(message: Message):
    chat_id = message.chat.id
    bot.send_message(chat_id, "bizda unday panel yoq")

@bot.message_handler(func= lambda message: True)
def exo(message):
    bot.reply_to(message, message.text)

bot.polling()
print("bot_ishladi......")














