import os
import telebot
import requests

# سحب المفاتيح السرية من إعدادات السيرفر (Environment Variables)
BOT_TOKEN = os.environ.get('BOT_TOKEN')
GROQ_API_KEY = os.environ.get('GROQ_API_KEY')

bot = telebot.TeleBot(BOT_TOKEN)

def get_groq_response(user_input):
    url = "https://api.groq.com/openai/v1/chat/completions"
    headers = {
        "Authorization": f"Bearer {GROQ_API_KEY}",
        "Content-Type": "application/json"
    }
    payload = {
        # نستخدم أحدث نموذج LLaMA 3.3 كما اتفقنا سابقاً
        "model": "llama-3.3-70b-versatile",
        "messages": [
            {"role": "system", "content": "أنت 'رفيق'، مساعد ذكي، ودود، وخبير في البرمجة والمعلومات العامة. أجب باللغة العربية بأسلوب راقٍ."},
            {"role": "user", "content": user_input}
        ]
    }
    
    try:
        response = requests.post(url, headers=headers, json=payload)
        response.raise_for_status()
        return response.json()['choices'][0]['message']['content']
    except Exception as e:
        return f"عذراً يا صديقي، حدث خطأ فني بسيط: {str(e)}"

@bot.message_handler(commands=['start', 'help'])
def send_welcome(message):
    welcome_text = "أهلاً بك! أنا رفيق، مساعدك الذكي. كيف يمكنني مساعدتك اليوم؟"
    bot.reply_to(message, welcome_text)

@bot.message_handler(func=lambda message: True)
def handle_message(message):
    # إرسال حالة "جاري الكتابة" ليعرف المستخدم أن البوت يفكر
    bot.send_chat_action(message.chat.id, 'typing')
    
    response = get_groq_response(message.text)
    bot.reply_to(message, response)

# تشغيل البوت
if __name__ == "__main__":
    print("رفيق يعمل الآن على السيرفر...")
    bot.infinity_polling()