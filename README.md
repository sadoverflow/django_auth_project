# Backend: аутентификация и авторизация (Django + DRF)

Тестовый проект: собственная система аутентификации, JWT, RBAC, middleware, mock-ресурсы.

## Стек

- Python 3.10+
- Django 5.x, Django REST Framework
- PostgreSQL
- PyJWT, bcrypt

## Запуск через Docker (рекомендуется)

Поднимает PostgreSQL и Django-приложение одной командой:

```bash
docker compose up --build
```

Приложение будет доступно на http://localhost:8000. Миграции выполняются автоматически при старте контейнера `web`.

Остановка: `docker compose down`. Данные PostgreSQL сохраняются в volume `postgres_data`.

Переменные окружения можно задать в `.env` (скопируйте из `env.example`) или передать в `docker compose run`.

## Подготовка окружения (без Docker)

```bash
# Виртуальное окружение
python3 -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate

# Зависимости
pip install -r requirements.txt
```

## База данных

**По умолчанию** используется **PostgreSQL**. Задайте параметры подключения через переменные окружения или `.env`:

```bash
POSTGRES_DB=auth_project
POSTGRES_USER=postgres
POSTGRES_PASSWORD=postgres
POSTGRES_HOST=127.0.0.1
POSTGRES_PORT=5432
```

Для быстрого локального старта **без установленного/запущенного PostgreSQL** переключитесь на SQLite:

```bash
export USE_SQLITE=1
```

Если видите ошибку `Connection refused` на порту 5432 — либо запустите PostgreSQL, либо используйте SQLite (команда выше).

## Запуск

**Вариант 1: с PostgreSQL** (сервер должен быть запущен на 127.0.0.1:5432):

```bash
cp env.example .env
python manage.py migrate
python manage.py runserver
```

**Вариант 2: без PostgreSQL (SQLite):**

```bash
export USE_SQLITE=1
python manage.py migrate
python manage.py runserver
```

## Структура проекта

```
auth_project/
├── config/                 # Настройки Django (settings, urls, wsgi, asgi)
├── app/
│   ├── users/              # Пользователи, soft delete (DELETE /users/me/)
│   ├── auth_app/           # Регистрация, логин (JWT)
│   ├── permissions/        # RBAC permission classes для DRF
│   ├── access_control/     # Роли, правила доступа, API для admin
│   ├── mock_views/         # GET /products/, GET /orders/ (mock)
│   ├── middleware/         # JWT → request.user
│   ├── services/           # Сервисы (хеш паролей, JWT)
│   └── utils/              # Утилиты
├── manage.py
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
├── entrypoint.sh
├── env.example
└── Django_auth_architecture_test_task.md  # ТЗ
```

## API (запланировано)

| Метод | Путь | Описание |
|-------|------|----------|
| POST | /auth/register/ | Регистрация (email, password) |
| POST | /auth/login/ | Вход, выдача JWT |
| DELETE | /users/me/ | Soft delete пользователя |
| GET | /products/ | Mock-список продуктов (с проверкой прав) |
| GET | /orders/ | Mock-список заказов (с проверкой прав) |
| GET/PATCH | /access_rules/ | Управление правилами доступа (роль admin) |

## Переменные окружения

| Переменная | Описание | По умолчанию |
|---|---|---|
| `DJANGO_SECRET_KEY` | Секрет Django | insecure placeholder |
| `DJANGO_DEBUG` | Режим отладки (1/0) | 1 |
| `POSTGRES_DB` | Имя базы | auth_project |
| `POSTGRES_USER` | Пользователь БД | postgres |
| `POSTGRES_PASSWORD` | Пароль БД | postgres |
| `POSTGRES_HOST` | Хост | 127.0.0.1 |
| `POSTGRES_PORT` | Порт | 5432 |
| `USE_SQLITE` | Использовать SQLite вместо PostgreSQL | — |
| `JWT_SECRET_KEY` | Секрет для подписи JWT | = DJANGO_SECRET_KEY |
| `JWT_ACCESS_LIFETIME_SECONDS` | Время жизни JWT (сек) | 3600 |

Подробное ТЗ — в файле `Django_auth_architecture_test_task.md`.
