import logging
from telegram import Update, ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardMarkup, InlineKeyboardButton
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

# Настройка логирования
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)

TOKEN = "8998154211:AAGHjvcBKnQDFVWgaqoSIOFULrWRHKTPjqs"

# --- ГЛАВНОЕ МЕНЮ ---
def get_main_keyboard():
    buttons = [
        [KeyboardButton("🤖 Нейросети"), KeyboardButton("✍️ Промпты")],
        [KeyboardButton("📊 Excel"), KeyboardButton("🎁 Полезные материалы")],
        [KeyboardButton("☕ О «Кофе с собой»")]
    ]
    return ReplyKeyboardMarkup(buttons, resize_keyboard=True)

# --- КНОПКА "НАЗАД" ---
def get_back_keyboard():
    buttons = [[KeyboardButton("☕ В главное меню")]]
    return ReplyKeyboardMarkup(buttons, resize_keyboard=True)

# --- /START ---
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    welcome_text = (
        "☕ Привет! Я AI-бариста из «Кофе с собой».\n\n"
        "Здесь можно разобраться с нейросетями, промптами "
        "и полезными цифровыми инструментами без ощущения, "
        "что тебя отправили учиться на программиста.\n\n"
        "👇 Что тебя интересует? Выбери команду:"
    )
    await update.message.reply_text(
        welcome_text,
        reply_markup=get_main_keyboard()
    )

# --- ОБРАБОТЧИК СООБЩЕНИЙ ---
async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text
    
    # ВЫВОДИМ ТЕКСТ В КОНСОЛЬ ДЛЯ ОТЛАДКИ
    print(f"ПОЛУЧЕН ТЕКСТ: '{text}'")
    print(f"ДЛИНА: {len(text)}")
    print(f"КОДЫ СИМВОЛОВ: {[ord(c) for c in text]}")
    
    # --- В ГЛАВНОЕ МЕНЮ ---
    if text == "☕ В главное меню":
        await start(update, context)
        return
    
    # --- НЕЙРОСЕТИ ---
    if text == "🤖 Нейросети":
        response = (
            "🤖 Нейросети\n\n"
            "Здесь я буду помогать выбирать нейросеть под конкретную задачу.\n\n"
            "Например:\n"
            "📝 написать текст\n"
            "🎨 создать изображение\n"
            "🎬 сделать видео\n"
            "📊 поработать с таблицей\n"
            "💡 придумать идеи\n\n"
            "Напиши, что именно тебе нужно сделать, и я помогу!"
        )
        await update.message.reply_text(
            response,
            reply_markup=get_back_keyboard()
        )
        return
    
    # --- ПРОМПТЫ ---
    if text == "✍️ Промпты":
        response = (
            "✍️ Промпты\n\n"
            "Здесь будут готовые запросы для нейросетей, которые можно не просто скопировать, "
            "а понять и адаптировать под свою задачу.\n\n"
            "Скоро здесь появится подборка полезных промптов! 🔜"
        )
        await update.message.reply_text(
            response,
            reply_markup=get_back_keyboard()
        )
        return
    
    # --- EXCEL ---
    if text == "📊 Excel":
        response = (
            "📊 Excel\n\n"
            "Здесь будем собирать способы использовать ИИ и автоматизацию, "
            "чтобы не тратить время на скучную ручную работу.\n\n"
            "Скоро здесь появятся полезные инструкции и шаблоны! 🔜"
        )
        await update.message.reply_text(
            response,
            reply_markup=get_back_keyboard()
        )
        return
    
    # --- ПОЛЕЗНЫЕ МАТЕРИАЛЫ ---
    if text == "🎁 Полезные материалы":
        response = (
            "🎁 Полезные материалы\n\n"
            "Здесь будут мои подборки, инструкции, промпты и другие полезные штуки, "
            "которые можно забрать и использовать сразу.\n\n"
            "Скоро здесь появится много интересного! 🔜"
        )
        await update.message.reply_text(
            response,
            reply_markup=get_back_keyboard()
        )
        return
    
    # --- О КАНАЛЕ ---
    if text == "☕ О «Кофе с собой»":
        response = (
            "☕ «Кофе с собой» — канал о нейросетях, полезных инструментах "
            "и цифровых штуках, которые действительно могут пригодиться "
            "в работе и жизни.\n\n"
            "Без гонки за каждой новой нейросетью.\n\n"
            "Разбираемся, что действительно стоит попробовать "
            "и как этим пользоваться."
        )
        
        inline_keyboard = InlineKeyboardMarkup([
            [InlineKeyboardButton("📢 Перейти в канал", url="https://t.me/cofesoboy")]
        ])
        
        await update.message.reply_text(
            response,
            reply_markup=inline_keyboard
        )
        
        await update.message.reply_text(
            "Чтобы вернуться в меню, нажмите кнопку ниже: 👇",
            reply_markup=get_back_keyboard()
        )
        return
    
    # --- ЛЮБОЙ ДРУГОЙ ТЕКСТ ---
    else:
        response = (
            "🤔 Я пока не умею отвечать на такие сообщения.\n\n"
            "Но я умею показывать меню! 👇\n"
            "Нажми на кнопки внизу или напиши /start"
        )
        await update.message.reply_text(
            response,
            reply_markup=get_main_keyboard()
        )

# --- ЗАПУСК ---
def main():
    print("☕ Запускаю AI-бариста «Кофе с собой»...")
    app = Application.builder().token(TOKEN).build()
    
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    
    print("☕ Бот работает! Нажмите Ctrl+C для остановки.")
    app.run_polling()

if __name__ == "__main__":
    main()