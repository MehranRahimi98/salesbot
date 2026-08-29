import telebot

bot = telebot.TeleBot('‌Bot token')

@bot.message_handler(commands=['start'])
def send_welcome(message):
    markup=telebot.types.ReplyKeyboardMarkup(resize_keyboard=True,input_field_placeholder='گزینه مورد نظر را انتخاب کنید.')
    markup.add('خرید محصول','راهنما','گپ با ادمین','تماس با ما')
    bot.reply_to(
            message,
            'سلام به ربات ساز فروشگاهی خوش آمدید.',
            reply_markup=markup
        )
@bot.message_handler(func=lambda message:message.text=='خرید محصول')
def Buy(message):
    bot.reply_to(message,'این ربات فعلا برای تست میباشد .')
bot.infinity_polling()