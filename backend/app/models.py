"""
Модели данных SQLAlchemy.
"""
from datetime import datetime
from sqlalchemy import Column, Integer, String, Boolean, DateTime, ForeignKey, func
from sqlalchemy.orm import relationship

from app.database import Base


class User(Base):
    """
    Модель пользователя Telegram.
    """
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    telegram_id = Column(Integer, unique=True, nullable=False, index=True)
    username = Column(String, nullable=True)
    first_name = Column(String, nullable=False)
    created_at = Column(DateTime, server_default=func.now())

    # Связь с задачами (каскадное удаление)
    tasks = relationship("Task", back_populates="user", cascade="all, delete-orphan")


class Task(Base):
    """
    Модель задачи (todo).
    """
    __tablename__ = "tasks"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(200), nullable=False)
    completed = Column(Boolean, default=False)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    created_at = Column(DateTime, server_default=func.now())

    # Обратная связь с пользователем
    user = relationship("User", back_populates="tasks")
