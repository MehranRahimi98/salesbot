import telebot

bot=telebot.TeleBot('8961499768:AAEkCUPcwy-Qhw6czq1fXW_OB0AkBYGEcN0')

@bot.message_handler(commands=['Hello','help'])
def send_welcome(message):
        bot.send_message(message.chat.id,'Welcome to the Sales bot')

bot.infinity_polling()