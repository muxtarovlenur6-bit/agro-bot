# AgroSmart AI Bot

Telegram bot for agriculture advice and weather information in Uzbekistan.

## Features

- 🌤 **Weather Information**: Get current weather for any city using OpenWeatherMap API
- 💧 **Irrigation Advice**: Tips on when to water crops
- 🌱 **Disease Detection**: Basic plant disease identification
- 🌾 **Fertilizer Recommendations**: Advice on fertilizers
- 📊 **Smart AI Advice**: Intelligent responses based on keywords
- 🌐 **Uptime Monitoring**: Health check endpoint for Uptime Robot

## Setup

1. **Install Dependencies**:
   ```bash
   pip install python-telegram-bot requests flask
   ```

2. **Configure API Keys**:
   - Get Telegram Bot Token from [@BotFather](https://t.me/botfather)
   - Get OpenWeatherMap API Key from [OpenWeatherMap](https://openweathermap.org/api)
   - Update `TOKEN` and `WEATHER_API` in `bot.py`

3. **Run the Bot**:
   ```bash
   python bot.py
   ```

## Deployment

The bot uses webhooks for deployment (better for free tiers) and polling for local testing.

### Railway
1. Upgrade to paid plan if needed.
2. Deploy as before.
3. In Railway dashboard, set environment variable: `WEBHOOK_URL=https://your-railway-url.up.railway.app`
4. The bot will use webhooks automatically.

### Heroku
1. Follow the steps in README.
2. After create app: `heroku config:set WEBHOOK_URL=https://your-app-name.herokuapp.com`
3. Deploy: `git push heroku main`

### Local
- No WEBHOOK_URL set, uses polling.

## Usage

- Start the bot with `/start`
- Use keyboard buttons or type commands like "ob-havo", "sug'orish", etc.
- For weather: "ob-havo [city]" (default: Sayxunobod)

## License

This project is open source.