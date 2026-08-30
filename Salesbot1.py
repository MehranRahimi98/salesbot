import telebot

bot = telebot.TeleBot('')

@bot.message_handler(commands=['start'])
def send_welcome(message):
    markup=telebot.types.ReplyKeyboardMarkup(resize_keyboard=True,input_field_placeholder='گزینه مورد نظر را انتخاب کنید.')
    markup.add('سفارش بات','راهنما','گپ با ادمین','تماس با ما')
    bot.reply_to(
            message,
            'سلام به ربات ساز فروشگاهی خوش آمدید.',
            reply_markup=markup
        )
@bot.message_handler(func=lambda message:message.text=='سفارش بات')
def Buy(message):
    markup1=telebot.types.InlineKeyboardMarkup()

    button1=telebot.types.InlineKeyboardButton("بات فروشگاه",callback_data='product1')
    button2=telebot.types.InlineKeyboardButton("بات شخصی",callback_data='product2')    
    button3=telebot.types.InlineKeyboardButton("بات دانلودر",callback_data='product3')

    markup1.add(button1)
    markup1.add(button2)
    markup1.add(button3)

    bot.send_message(message.chat.id,'نوع بات',reply_markup=markup1)

@bot.callback_query_handler(func=lambda call:True)
def send_keyboard(call):
    if call.data=='product1':
        bot.send_message(call.message.chat.id,'این بخش از ربات در حال بروزرسانی میباشد ...')
    elif call.data=='product2':
        bot.send_message(call.message.chat.id,'لطفا نام بات شخصی رو بفرستید.')
    elif call.data=='product3':
        bot.send_message(call.message.chat.id,'لطفا فایل دانلودی را بفرستید.')
bot.infinity_polling()