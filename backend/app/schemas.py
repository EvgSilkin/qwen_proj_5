"""
Pydantic схемы для валидации данных.
"""
from datetime import datetime
from typing import Optional
from pydantic import BaseModel, ConfigDict


# ==================== User Schemas ====================

class UserBase(BaseModel):
    """Базовая схема пользователя."""
    telegram_id: int
    username: Optional[str] = None
    first_name: str


class UserCreate(UserBase):
    """Схема для создания пользователя."""
    pass


class UserResponse(UserBase):
    """Схема ответа с данными пользователя."""
    id: int
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


# ==================== Task Schemas ====================

class TaskBase(BaseModel):
    """Базовая схема задачи."""
    title: str
    completed: bool = False


class TaskCreate(BaseModel):
    """Схема для создания задачи."""
    title: str


class TaskUpdate(BaseModel):
    """Схема для обновления задачи."""
    title: Optional[str] = None
    completed: Optional[bool] = None


class TaskResponse(TaskBase):
    """Схема ответа с данными задачи."""
    id: int
    user_id: int
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


# ==================== Auth Schemas ====================

class TelegramVerifyRequest(BaseModel):
    """Запрос на верификацию Telegram initData."""
    initData: str


class TokenResponse(BaseModel):
    """Ответ с JWT токеном."""
    access_token: str
    token_type: str = "bearer"
    user: UserResponse
