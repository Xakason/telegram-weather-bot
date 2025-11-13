import telebot
import requests

# === Настройки (токен, который ты прислал) ===
BOT_TOKEN = '8593654081:AAGUKkCY8fo9eNWahwyOu-4XSfEYEtQY__8'
WEATHER_API_KEY = '537024e8dcdc453fc4bb64c3e76a9218'
# ============================================

bot = telebot.TeleBot(BOT_TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(message.chat.id, "Привет! ☀️ Напиши мне город, и я покажу погоду.")

@bot.message_handler(func=lambda message: True)
def get_weather(message):
    city = message.text.strip()
    url = f'https://api.openweathermap.org/data/2.5/weather?q={city}&appid={WEATHER_API_KEY}&units=metric&lang=ru'
    res = requests.get(url)

    if res.status_code == 200:
        data = res.json()
        temp = data["main"]["temp"]
        description = data["weather"][0]["description"].capitalize()
        humidity = data["main"]["humidity"]
        wind = data["wind"]["speed"]

        answer = (
            f"🌆 Город: {city}\n"
            f"🌡 Температура: {temp}°C\n"
            f"☁️ Погода: {description}\n"
            f"💧 Влажность: {humidity}%\n"
            f"💨 Ветер: {wind} м/с"
        )
    else:
        answer = "❌ Не удалось найти такой город. Проверь название."

    bot.send_message(message.chat.id, answer)

if __name__ == '__main__':
    print("Бот погоды запущен...")
    bot.polling(none_stop=True)

