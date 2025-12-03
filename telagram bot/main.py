import telebot
from deep_translator import GoogleTranslator

BOT_TOKEN = "7929494853:AAFpnhGiauDyHhpKc1BssUPsmayD7BXdojk"
bot = telebot.TeleBot(BOT_TOKEN)

# /start komandasi
@bot.message_handler(commands=['start'])
def start(message):
    text = (
        "👋 Assalomu alaykum!\n"
        "Men *Inglizcha → O‘zbekcha* tarjimon botman 🤖\n\n"
        "📝 Menga inglizcha so‘z yoki gap yuboring — men uni o‘zbek tiliga tarjima qilib beraman.\n\n"
        "Boshlaymizmi? 😊"
    )
    bot.send_message(message.chat.id, text, parse_mode="Markdown")

# Matn kelganda tarjima qilish
@bot.message_handler(func=lambda message: True)
def translate_text(message):
    text = message.text.strip()

    try:
        translated = GoogleTranslator(source='english', target='uzbek').translate(text)
        bot.send_message(message.chat.id, f"🇬🇧→🇺🇿\n{translated}")
    except Exception as e:
        print("❌ Xatolik:", e)
        bot.send_message(message.chat.id, "Tarjima qilishda xatolik yuz berdi 😔")

print("🤖 Bot ishga tushdi...")
bot.infinity_polling()