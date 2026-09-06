import telebot
import sqlite3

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

user_state={}
@bot.callback_query_handler(func=lambda call:True)
def send_keyboard(call):
    if call.data=='product1':
        bot.send_message(call.message.chat.id,'این بخش از ربات در حال بروزرسانی میباشد ...')
    elif call.data=='product2':
        user_state[call.message.chat.id]='در حال دریافت نام بات'
        bot.send_message(call.message.chat.id,'لطفا نام بات شخصی رو بفرستید.')
    elif call.data=='product3':
        bot.send_message(call.message.chat.id,'لطفا فایل دانلودی را بفرستید.')


@bot.message_handler(func=lambda message:True)
def get_input(message):
    if user_state.get(message.chat.id)=='در حال دریافت نام بات':
        bot.send_message(message.chat.id,f'نام بات {message.text}دریافت شد.')

        del user_state[message.chat.id]
Sales_db=sqlite3.connect('test_db.db',check_same_thread=False)
sales_cursor=Sales_db.cursor()
sales_cursor.execute('''create table IF NOT EXISTS users(
                        chat_id TEXT,
                        amount INTEGER,
                        status TEXT
);
''')
Sales_db.commit()
bot.infinity_polling()