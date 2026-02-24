"""
Настройка базы данных SQLAlchemy.
"""
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

from app.config import DATABASE_URL

# Создание движка SQLite
engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}  # Требуется для SQLite
)

# Сессия базы данных
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Базовый класс для моделей
Base = declarative_base()


def get_db():
    """
    Зависимость для получения сессии базы данных.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def init_db():
    """
    Инициализация базы данных - создание всех таблиц.
    """
    from app.models import User, Task  # Импортируем модели для регистрации
    Base.metadata.create_all(bind=engine)
    print("База данных успешно инициализирована!")
