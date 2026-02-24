"""
Router для аутентификации.
"""
from fastapi import APIRouter, HTTPException, status

from app.schemas import TelegramVerifyRequest, TokenResponse, UserResponse
from app.auth import verify_init_data, create_access_token
from app.database import SessionLocal
from app.models import User, Task
from app.config import DEFAULT_TASKS

router = APIRouter(prefix="/api/auth", tags=["auth"])


@router.post("/verify", response_model=TokenResponse)
async def verify_telegram(request: TelegramVerifyRequest):
    """
    Верификация Telegram initData и получение JWT токена.
    
    При первом входе автоматически регистрирует пользователя
    и создает задачи по умолчанию.
    
    Args:
        request: Запрос с initData от Telegram WebApp
        
    Returns:
        JWT токен и данные пользователя
        
    Raises:
        HTTPException: Если верификация не удалась
    """
    # Верификация initData
    user_data = verify_init_data(request.InitData)
    
    if not user_data:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Неверные данные Telegram"
        )
    
    telegram_id = user_data.get('id')
    username = user_data.get('username')
    first_name = user_data.get('first_name', 'User')
    
    db = SessionLocal()
    try:
        # Поиск существующего пользователя
        user = db.query(User).filter(User.telegram_id == telegram_id).first()
        
        if not user:
            # Создание нового пользователя
            user = User(
                telegram_id=telegram_id,
                username=username,
                first_name=first_name
            )
            db.add(user)
            db.commit()
            db.refresh(user)
            
            # Создание задач по умолчанию для нового пользователя
            for task_title in DEFAULT_TASKS:
                task = Task(
                    title=task_title,
                    user_id=user.id
                )
                db.add(task)
            db.commit()
        
        # Создание JWT токена
        access_token = create_access_token(
            data={"sub": user.id, "telegram_id": user.telegram_id}
        )
        
        return TokenResponse(
            access_token=access_token,
            user=UserResponse(
                id=user.id,
                telegram_id=user.telegram_id,
                username=user.username,
                first_name=user.first_name,
                created_at=user.created_at
            )
        )
    finally:
        db.close()
