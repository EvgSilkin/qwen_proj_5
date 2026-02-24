"""
Telegram бот для Todo приложения.
"""
import logging
from telegram import Update, ReplyKeyboardMarkup, KeyboardButton, WebAppInfo
from telegram.ext import (
    Application,
    CommandHandler,
    ContextTypes,
    MessageHandler,
    filters
)

from app.config import TELEGRAM_BOT_TOKEN, FRONTEND_URL
from app.database import SessionLocal
from app.models import User, Task

# Настройка логирования
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)


async def start_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """
    Обработчик команды /start.
    
    Отправляет приветственное сообщение с кнопкой для открытия Mini App.
    """
    user = update.effective_user
    
    # Создаем reply-клавиатуру с кнопкой для открытия Mini App
    keyboard = [
        [KeyboardButton("📋 Открыть список задач", web_app=WebAppInfo(url=FRONTEND_URL))]
    ]
    reply_markup = ReplyKeyboardMarkup(
        keyboard,
        resize_keyboard=True,
        one_time_keyboard=False
    )
    
    welcome_message = (
        f"👋 Привет, {user.first_name}!\n\n"
        "Я ваш персональный Todo-бот.\n"
        "Нажмите на кнопку ниже, чтобы открыть список задач,\n"
        "или используйте команду /tasks для просмотра задач в чате."
    )
    
    await update.message.reply_text(
        welcome_message,
        reply_markup=reply_markup
    )


async def tasks_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """
    Обработчик команды /tasks.
    
    Отправляет список всех задач пользователя в текстовом виде.
    """
    user = update.effective_user
    
    # Получаем сессию БД
    db = SessionLocal()
    try:
        # Находим пользователя по telegram_id
        db_user = db.query(User).filter(User.telegram_id == user.id).first()
        
        if not db_user:
            await update.message.reply_text(
                "❌ Вы еще не зарегистрированы.\n"
                "Откройте Mini App через кнопку для начала работы."
            )
            return
        
        # Получаем задачи пользователя
        tasks = db.query(Task).filter(Task.user_id == db_user.id).all()
        
        if not tasks:
            await update.message.reply_text(
                "📋 Ваши задачи:\n\n"
                "Список задач пуст.\n"
                "Добавьте первую задачу через Mini App!"
            )
            return
        
        # Формируем сообщение со списком задач
        message_lines = ["📋 Ваши задачи:"]
        
        for idx, task in enumerate(tasks, 1):
            if task.completed:
                status_emoji = "✅"
                status_text = " (выполнено)"
            else:
                status_emoji = "🔴"
                status_text = ""
            
            message_lines.append(f"{idx}. {status_emoji} {task.title}{status_text}")
        
        message = "\n".join(message_lines)
        await update.message.reply_text(message)
        
    finally:
        db.close()


async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """
    Обработчик текстовых сообщений.
    
    Игнорирует все сообщения, кроме команд.
    """
    pass


def run_bot():
    """
    Запуск Telegram бота.
    """
    if not TELEGRAM_BOT_TOKEN:
        logger.error("TELEGRAM_BOT_TOKEN не настроен!")
        return
    
    # Создаем приложение
    application = Application.builder().token(TELEGRAM_BOT_TOKEN).build()
    
    # Регистрируем обработчики команд
    application.add_handler(CommandHandler("start", start_command))
    application.add_handler(CommandHandler("tasks", tasks_command))
    
    # Регистрируем обработчик сообщений (для кнопки WebApp)
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    
    # Запускаем бота
    logger.info("Запуск бота...")
    application.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == "__main__":
    run_bot()
