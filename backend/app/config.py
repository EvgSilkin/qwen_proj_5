"""
Конфигурация приложения.
Загружает переменные окружения из .env файла.
"""
import os
from dotenv import load_dotenv

# Загрузка переменных окружения из .env файла
load_dotenv()

TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN", "")
SECRET_KEY = os.getenv("SECRET_KEY", "your-secret-key-change-in-production")
ALGORITHM = os.getenv("ALGORITHM", "HS256")
ACCESS_TOKEN_EXPIRE_MINUTES = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "10080"))
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./todos.db")
FRONTEND_URL = os.getenv("FRONTEND_URL", "http://localhost:5173")

# Задачи по умолчанию для новых пользователей
DEFAULT_TASKS = [
    "Купить хлеб",
    "Сделать зарядку"
]
