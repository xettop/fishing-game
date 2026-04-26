# 🎣 Бот для игры "Рыбалка"
# Токен НЕ хранится в коде — он читается из переменных окружения
# Этот файл безопасно загружать на GitHub

import os
import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, ContextTypes

# Токен берётся из переменной окружения — не из кода!
BOT_TOKEN = os.environ.get("BOT_TOKEN")
GAME_URL = os.environ.get("GAME_URL")

if not BOT_TOKEN:
    raise ValueError("❌ Переменная BOT_TOKEN не задана! Добавь её в настройках сервера.")
if not GAME_URL:
    raise ValueError("❌ Переменная GAME_URL не задана! Добавь её в настройках сервера.")

logging.basicConfig(level=logging.INFO)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    name = user.first_name or "Рыбак"
    
    keyboard = [[InlineKeyboardButton("🎣 Играть!", callback_data="play")]]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await update.message.reply_text(
        f"Привет, {name}! 🎣\n\n"
        f"Добро пожаловать в игру *Рыбалка*!\n"
        f"Лови рыбу, набирай очки и попади в таблицу рекордов!\n\n"
        f"Нажми кнопку ниже чтобы начать:",
        parse_mode="Markdown",
        reply_markup=reply_markup
    )

async def play_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer(url=GAME_URL)

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🎣 *Как играть:*\n\n"
        "1. Нажми *Играть* — удочка забросится в воду\n"
        "2. Жди — появится надпись *Клюёт!*\n"
        "3. Быстро нажми кнопку — вытащи рыбу!\n\n"
        "🐟 Разные рыбы водятся на разной глубине\n"
        "🏆 Твой рекорд сохраняется автоматически\n\n"
        "/start — начать заново",
        parse_mode="Markdown"
    )

if __name__ == "__main__":
    app = ApplicationBuilder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CallbackQueryHandler(play_callback, pattern="^play$"))
    
    print("🎣 Бот запущен! Нажми Ctrl+C чтобы остановить.")
    app.run_polling()
