"""
AgroSmart AI Bot - Telegram bot for agriculture advice and weather information.
Features: Weather API integration, smart advice, uptime monitoring.
"""

from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes
import requests
import random
import os

# Bot configuration
TOKEN = "8708581616:AAGNmNX-9VcgZsbTdM4K-wPl1KD5sWPvt2c"
WEATHER_API = "YOUR_OPENWEATHERMAP_API_KEY"  # Get from OpenWeatherMap

# Keyboard layout
keyboard = [
    ["🌤 Ob-havo", "💧 Sug‘orish"],
    ["🌱 Kasallik", "🌾 O‘g‘it"],
    ["📊 Aqlli maslahat"]
]
reply_markup = ReplyKeyboardMarkup(keyboard, resize_keyboard=True)

# 🌾 SMART AI LOGIC (offline AI)
def smart_advice(text):
    """
    Provides smart agriculture advice based on user input keywords.

    Args:
        text (str): User message text.

    Returns:
        str: Advice message.
    """
    text = text.lower()

    if "quruq" in text or "issiq" in text:
        return "💧 Suv ko‘p bug‘lanadi, ertalab sug‘orish tavsiya etiladi."

    if "sariq" in text or "barg" in text:
        return "🌱 O‘simlikda stress bor, o‘g‘it yoki kasallik tekshiriladi."

    if "hosil" in text:
        return "📈 Hosildorlik uchun muntazam sug‘orish va o‘g‘it muhim."

    return "🌱 Umumiy tavsiya: Tuproqni tekshirib, reja asosida sug‘oring."

# 🌤 OB-HAVO
def get_weather(city="Sayxunobod"):
    """
    Fetches weather information from OpenWeatherMap API.
    
    Args:
        city (str): City name for weather query.
    
    Returns:
        str: Formatted weather information or error message.
    """
    try:
        url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={WEATHER_API}&units=metric"
        data = requests.get(url).json()

        if data.get("cod") != 200:
            return f"🌤 {city} uchun ob-havo topilmadi. Shahar nomini tekshiring."

        temp = data["main"]["temp"]
        humidity = data["main"]["humidity"]
        wind_speed = data["wind"]["speed"]
        desc = data["weather"][0]["description"]

        return f"🌤 {city}\n🌡 Harorat: {temp}°C\n💧 Namlik: {humidity}%\n🌬 Shamol tezligi: {wind_speed} m/s\n☁️ Tavsif: {desc}"

    except:
        return "🌤 Ob-havo ma'lumotlari yuklanmadi. Keyinroq urinib ko'ring."

# 🚀 START
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """
    Handles the /start command and sends welcome message with keyboard.
    """
    await update.message.reply_text(
        "🌱 AgroSmart AI Botga xush kelibsiz!\nTugmalardan foydalaning 👇",
        reply_markup=reply_markup
    )

# 💬 HANDLER
async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """
    Handles incoming text messages and responds based on keywords.
    """
    text = update.message.text.lower()

    # 🌤 OB-HAVO
    if "ob-havo" in text:
        parts = text.split()
        if len(parts) > 1:
            city = " ".join(parts[1:])
        else:
            city = "Sayxunobod"
        reply = get_weather(city)

    # 💧 SUG‘ORISH
    elif "sug‘orish" in text:
        reply = "💧 Tuproq quruq bo‘lsa sug‘oring. Ertalab eng yaxshi vaqt."

    # 🌱 KASALLIK
    elif "kasallik" in text:
        reply = "🌱 Barglarda dog‘ bo‘lsa kasallik bo‘lishi mumkin."

    # 🌾 O‘G‘IT
    elif "o‘g‘it" in text:
        reply = "🌾 Azotli o‘g‘it o‘sishni tezlashtiradi."

    # 📊 AI MASLAHAT
    elif "aqlli" in text:
        reply = "🧠 " + smart_advice(text)

    else:
        reply = "👇 Tugmalardan foydalaning yoki savol yozing."

    await update.message.reply_text(reply, reply_markup=reply_markup)

# ⚙️ MAIN APPLICATION SETUP AND RUN
if __name__ == "__main__":
    app = ApplicationBuilder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    port = int(os.environ.get('PORT', 5000))
    webhook_url = os.getenv('WEBHOOK_URL')

    if webhook_url:
        print(f"Running with webhooks on {webhook_url}/webhook")
        app.run_webhook(listen='0.0.0.0', port=port, webhook_url=webhook_url + '/webhook')
    else:
        print("🌱 AGRO SMART AI BOT ishlayapti... (Polling)")
        app.run_polling()