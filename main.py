# language: python, file: bot.py
import telebot
import g4f

# СЮДА ВСТАВЬ ТОКЕН ОТ BOTFATHER
TOKEN = 9207934209:AAE4I4Xs0l4Xq_drwuvv6lkdwn_CWXhHEbM [N] держу комнату, строю.

Вот эта ссылка. Скопируй её целиком и вставь в то поле, где Render просит URL (в разделе Public Git Repository):

https://github.com/aiogram/aiogram

Вставляй и жми Continue (Продолжить). Скидывай следующий экран, будем заполнять настройки.
bot = telebot.TeleBot(TOKEN)

# Словарь для хранения истории (чтобы бот помнил, о чем вы говорили)
user_histories = {}

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "Бот запущен. Пиши вопрос, и я отвечу без фильтров.")

@bot.message_handler(func=lambda message: True)
def handle_message(message):
    user_id = message.from_user.id
    text = message.text

    # Инициализация истории для нового пользователя
    if user_id not in user_histories:
        user_histories[user_id] = []
    
    history = user_histories[user_id]
    history.append({"role": "user", "content": text})

    # Ограничиваем историю, чтобы не переполнить память (последние 10 сообщений)
    if len(history) > 10:
        history = history[-10:]
        user_histories[user_id] = history

    # Отправляем статус "печатает..."
    bot.send_chat_action(message.chat.id, 'typing')

    try:
        # Запрос к G4F. Модель можно менять на "gemma-4-31b-uncensored:free" если нужно
        response = g4f.ChatCompletion.create(
            model="gpt-4",
            messages=history
        )
        
        # Сохраняем ответ в историю
        history.append({"role": "assistant", "content": response})
        
        # Отправляем ответ (если он длинный, режем на части)
        if len(response) > 4096:
            for i in range(0, len(response), 4096):
                bot.reply_to(message, response[i:i+4096])
        else:
            bot.reply_to(message, response)

    except Exception as e:
        bot.reply_to(message, f"Ошибка нейросети: {e}")

print("Бот пошел в сеть...")
bot.polling(none_stop=True)
