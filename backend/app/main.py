"""
Главный файл FastAPI приложения.
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.database import init_db
from app.config import FRONTEND_URL
from app.routers import auth, tasks

# Создание приложения FastAPI
app = FastAPI(
    title="Telegram Todo API",
    description="API для Todo приложения с Telegram Mini App",
    version="1.0.0"
)

# Настройка CORS для фронтенда
app.add_middleware(
    CORSMiddleware,
    allow_origins=[FRONTEND_URL, "http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Подключение роутеров
app.include_router(auth.router)
app.include_router(tasks.router)


@app.on_event("startup")
async def startup_event():
    """
    Инициализация базы данных при запуске приложения.
    """
    init_db()


@app.get("/")
async def root():
    """
    Корневой эндпоинт.
    """
    return {
        "message": "Telegram Todo API",
        "docs": "/docs",
        "redoc": "/redoc"
    }


@app.get("/health")
async def health_check():
    """
    Проверка здоровья API.
    """
    return {"status": "healthy"}
