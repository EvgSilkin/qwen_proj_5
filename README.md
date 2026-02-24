# Telegram Todo App 📋

Todo-приложение с интеграцией Telegram Mini App.

## Технологический стек

- **Backend**: FastAPI (Python 3.11+)
- **База данных**: SQLite + SQLAlchemy
- **Telegram Bot**: python-telegram-bot (версия 20+)
- **Frontend**: Vue 3 (Composition API) + Vite + Pinia

## Функциональные возможности

### Telegram Bot
- Команда `/start` → приветственное сообщение и кнопка "📋 Открыть список задач"
- При нажатии на кнопку открывается Mini App
- Команда `/tasks` → список всех задач в чате

### Mini App
- Авторизация через Telegram (верификация initData)
- Создание, редактирование, удаление задач
- Отметка выполнения задач
- Фильтрация: Все / Активные / Выполненные
- Адаптивный дизайн под мобильные устройства

## Структура проекта

```
telegram-todo-app/
├── backend/
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py           # FastAPI приложение
│   │   ├── config.py         # Конфигурация
│   │   ├── database.py       # Настройка БД
│   │   ├── models.py         # SQLAlchemy модели
│   │   ├── schemas.py        # Pydantic схемы
│   │   ├── auth.py           # JWT и верификация Telegram
│   │   ├── dependencies.py   # FastAPI зависимости
│   │   ├── routers/
│   │   │   ├── auth.py       # Auth endpoints
│   │   │   └── tasks.py      # Tasks CRUD endpoints
│   │   └── telegram_bot/
│   │       ├── __init__.py
│   │       └── bot.py        # Telegram бот
│   ├── .env                  # Переменные окружения
│   └── requirements.txt      # Python зависимости
├── frontend/
│   ├── index.html
│   ├── package.json
│   ├── vite.config.js
│   └── src/
│       ├── main.js
│       ├── App.vue
│       ├── stores/
│       │   ├── auth.js       # Auth store (Pinia)
│       │   └── tasks.js      # Tasks store (Pinia)
│       ├── composables/
│       │   └── useTelegram.js # Telegram WebApp composable
│       └── components/
│           ├── TodoList.vue
│           ├── TodoItem.vue
│           ├── AddTodoForm.vue
│           └── LoadingSpinner.vue
└── README.md
```

## Инструкция по запуску

### 1. Получение токена Telegram бота

1. Откройте Telegram и найдите [@BotFather](https://t.me/BotFather)
2. Отправьте команду `/newbot`
3. Введите имя бота (например, `My Todo Bot`)
4. Введите username бота (должен заканчиваться на `bot`, например `my_todo_app_bot`)
5. Скопируйте полученный токен

### 2. Настройка Backend

```bash
# Перейдите в директорию backend
cd backend

# Создайте виртуальное окружение
python -m venv venv

# Активируйте виртуальное окружение
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# Установите зависимости
pip install -r requirements.txt

# Отредактируйте файл .env и вставьте ваш токен бота
# TELEGRAM_BOT_TOKEN=your_bot_token_here

# Инициализируйте базу данных
python -c "from app.database import init_db; init_db()"
```

### 3. Запуск Backend

```bash
# В одном терминале запустите FastAPI сервер
uvicorn app.main:app --reload --port 8000

# В другом терминале запустите Telegram бота
python -m app.telegram_bot.bot
```

### 4. Настройка и запуск Frontend

```bash
# Перейдите в директорию frontend
cd frontend

# Установите зависимости
npm install

# Запустите сервер разработки
npm run dev
```

Frontend будет доступен по адресу: http://localhost:5173

### 5. Подключение к Telegram

1. Найдите вашего бота в Telegram
2. Отправьте команду `/start`
3. Нажмите на кнопку "📋 Открыть список задач"
4. Mini App откроется внутри Telegram

## API Endpoints

### Auth
- `POST /api/auth/verify` - Верификация Telegram initData

### Tasks (требуют авторизации)
- `GET /api/tasks` - Список задач пользователя
- `POST /api/tasks` - Создать задачу
- `PUT /api/tasks/{id}` - Обновить задачу
- `DELETE /api/tasks/{id}` - Удалить задачу

### Документация API
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## Команды бота

| Команда | Описание |
|---------|----------|
| `/start` | Приветствие и кнопка для открытия Mini App |
| `/tasks` | Показать список задач в чате |

## Особенности реализации

### Backend
- JWT аутентификация с токеном на 7 дней
- Верификация Telegram initData через HMAC-SHA256
- Автоматическая регистрация пользователя при первом входе
- Создание задач по умолчанию: "Купить хлеб", "Сделать зарядку"
- Каскадное удаление задач при удалении пользователя

### Frontend
- Pinia для управления состоянием
- Telegram WebApp API для нативных диалогов
- Оптимистичные обновления UI
- Адаптивный дизайн с поддержкой темы Telegram
- Composition API для реактивности

## Переменные окружения (backend/.env)

```env
TELEGRAM_BOT_TOKEN=your_bot_token_here
SECRET_KEY=your-secret-key-change-in-production
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=10080
DATABASE_URL=sqlite:///./todos.db
FRONTEND_URL=http://localhost:5173
```

## Генерация SECRET_KEY

```python
import secrets
print(secrets.token_urlsafe(32))
```

## Troubleshooting

### Ошибка CORS
Убедитесь, что FRONTEND_URL в .env совпадает с адресом, по которому доступен frontend.

### Бот не отвечает
Проверьте, что TELEGRAM_BOT_TOKEN правильно указан в .env и бот запущен.

### Mini App не открывается
Проверьте, что frontend запущен и доступен по адресу, указанному в настройках бота.

## Лицензия

MIT
