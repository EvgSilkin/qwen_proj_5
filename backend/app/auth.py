"""
Модуль аутентификации и верификации Telegram initData.
"""
import hmac
import hashlib
import jwt
from datetime import datetime, timedelta
from urllib.parse import parse_qs
from typing import Optional, Dict

from app.config import TELEGRAM_BOT_TOKEN, SECRET_KEY, ALGORITHM, ACCESS_TOKEN_EXPIRE_MINUTES


def parse_init_data(init_data: str) -> Dict[str, str]:
    """
    Парсинг initData от Telegram.
    
    Args:
        init_data: Строка initData от Telegram WebApp
        
    Returns:
        Словарь с параметрами
    """
    return {key: value[0] for key, value in parse_qs(init_data).items()}


def verify_init_data(init_data: str) -> Optional[Dict]:
    """
    Верификация подписи initData от Telegram.
    
    Использует HMAC-SHA256 с ключом, полученным из токена бота.
    
    Args:
        init_data: Строка initData от Telegram WebApp
        
    Returns:
        Данные пользователя (user) если верификация успешна, иначе None
    """
    try:
        parsed_data = parse_init_data(init_data)
        
        # Получаем хеш и данные для проверки
        received_hash = parsed_data.get('hash')
        if not received_hash:
            return None
        
        # Удаляем hash из данных для проверки
        data_check_arr = []
        for key, value in parsed_data.items():
            if key != 'hash':
                data_check_arr.append(f"{key}={value}")
        
        # Сортируем по алфавиту
        data_check_arr.sort()
        data_check_string = '\n'.join(data_check_arr)
        
        # Создаем ключ для HMAC из токена бота
        secret_key = hmac.new(
            b"WebAppData",
            TELEGRAM_BOT_TOKEN.encode('utf-8'),
            hashlib.sha256
        ).digest()
        
        # Вычисляем хеш
        calculated_hash = hmac.new(
            secret_key,
            data_check_string.encode('utf-8'),
            hashlib.sha256
        ).hexdigest()
        
        # Сравниваем хеши
        if calculated_hash != received_hash:
            return None
        
        # Проверяем валидность данных пользователя (не старше 24 часов)
        auth_date = parsed_data.get('auth_date')
        if auth_date:
            auth_timestamp = int(auth_date)
            current_timestamp = int(datetime.now().timestamp())
            if current_timestamp - auth_timestamp > 86400:  # 24 часа
                return None
        
        # Парсим данные пользователя из user JSON
        import json
        user_data = parsed_data.get('user')
        if user_data:
            user = json.loads(user_data)
            return user
        
        return None
        
    except Exception as e:
        print(f"Ошибка верификации initData: {e}")
        return None


def create_access_token(data: dict, expires_delta: Optional[timedelta] = None) -> str:
    """
    Создание JWT токена.
    
    Args:
        data: Данные для кодирования в токене
        expires_delta: Время действия токена
        
    Returns:
        JWT токен
    """
    to_encode = data.copy()
    
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    
    to_encode.update({"exp": expire})
    
    encoded_jwt = jwt.encode(
        to_encode,
        SECRET_KEY,
        algorithm=ALGORITHM
    )
    
    return encoded_jwt


def decode_access_token(token: str) -> Optional[Dict]:
    """
    Декодирование JWT токена.
    
    Args:
        token: JWT токен
        
    Returns:
        Данные из токена или None если токен невалиден
    """
    try:
        payload = jwt.decode(
            token,
            SECRET_KEY,
            algorithms=[ALGORITHM]
        )
        return payload
    except jwt.ExpiredSignatureError:
        return None
    except jwt.InvalidTokenError:
        return None
