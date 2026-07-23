import telebot
import requests
import os

BOT_TOKEN = "8888726151:AAE4WCbmJ59yGxIYMmMWu-eOrL65Di5tOv8"
bot = telebot.TeleBot(BOT_TOKEN)

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "أهلاً بك! أرسل لي رابط فيديو من تيك توك لتحميله.")

@bot.message_handler(func=lambda message: True)
def download_tiktok(message):
    url = message.text.strip()
    
    if "tiktok.com" not in url:
        return

    msg = bot.reply_to(message, "جاري التحميل... ⏳")
    
    try:
        api_url = f"https://tikwm.com/api/?url={url}"
        response = requests.get(api_url).json()

        if response.get("code") == 0:
            video_url = response["data"]["play"]
            bot.send_video(message.chat.id, video_url, reply_to_message_id=message.message_id)
            bot.delete_message(message.chat.id, msg.message_id)
        else:
            bot.edit_message_text("عذراً، تعذر استخراج الفيديو من هذا الرابط.", message.chat.id, msg.message_id)

    except Exception as e:
        bot.edit_message_text(f"حدث خطأ أثناء التحميل:\n{e}", message.chat.id, msg.message_id)

print("البوت يعمل الآن...")
bot.infinity_polling()
