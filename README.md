# Auth-System
Auth System - Кастомная система аутентификации и авторизации

О проекте
Система аутентификации и авторизации с собственной реализацией контроля доступа, построенная на Django REST Framework. Система предоставляет гибкую ролевую модель управления правами доступа к ресурсам.

Основные возможности

Аутентификация - регистрация, вход, выход, JWT токены
Управление пользователями - профиль, мягкое удаление, обновление данных
Ролевая модель - гибкая система ролей и разрешений
Контроль доступа - проверка прав на уровне ресурсов и действий
Административный интерфейс - управление ролями и разрешениями
Mock бизнес-объекты - проекты, задачи, документы для демонстрации
Архитектура системы

Схема базы данных

users
├── id (PK)
├── email (UNIQUE)
├── password_hash
├── first_name
├── last_name
├── patronymic
├── is_active
├── is_superuser
├── created_at
├── updated_at
└── deleted_at

roles
├── id (PK)
├── name (UNIQUE)
└── description

user_roles
├── user_id (FK)
└── role_id (FK)

permissions
├── id (PK)
├── resource_type
├── resource_id (NULLABLE)
├── action
└── description

role_permissions
├── role_id (FK)
└── permission_id (FK)

Модель разрешений

Ресурсы: project, task, document, user
Действия: read, write, update, delete, manage
Уровни доступа: глобальный (resource_id = NULL) и ресурс-специфичный


Установка и настройка

Предварительные требования
Python 3.8+
PostgreSQL 12+
pip

1. Клонирование репозитория
bash
git clone <repository-url>
cd auth_system
2. Создание виртуального окружения
bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# или
venv\Scripts\activate  # Windows
3. Установка зависимостей
bash
pip install -r requirements.txt
4. Настройка базы данных
Создайте базу данных PostgreSQL:

sql
CREATE DATABASE auth_system;
CREATE USER auth_user WITH PASSWORD 'auth_password';
GRANT ALL PRIVILEGES ON DATABASE auth_system TO auth_user;
5. Настройка переменных окружения
Создайте файл .env в корне проекта:

env
SECRET_KEY=your-secret-key-here
DB_NAME=auth_system
DB_USER=auth_user
DB_PASSWORD=auth_password
DB_HOST=localhost
DB_PORT=5432
DEBUG=True
6. Применение миграций
bash
python manage.py migrate
7. Загрузка тестовых данных
bash
python manage.py seed_data
8. Запуск сервера
bash
python manage.py runserver
Приложение будет доступно по адресу: http://localhost:8000

Тестовые данные
После выполнения команды seed_data создаются:

Пользователи:
admin@company.com (password: admin123) - суперпользователь

manager@company.com (password: manager123) - менеджер проектов

developer@company.com (password: developer123) - разработчик

viewer@company.com (password: viewer123) - наблюдатель

Роли и разрешения:
Роль	Разрешения
admin	Все разрешения
project_manager	Чтение/запись/обновление проектов и задач
developer	Чтение/запись/обновление задач
viewer	Только чтение

API Endpoints
Аутентификация
Метод	Endpoint	Описание	Доступ
POST	/api/auth/register/	Регистрация	Публичный
POST	/api/auth/login/	Вход в систему	Публичный
POST	/api/auth/logout/	Выход из системы	Аутентиф.
GET	/api/auth/profile/	Получить профиль	Аутентиф.
PUT	/api/auth/profile/update/	Обновить профиль	Аутентиф.
DELETE	/api/auth/profile/delete/	Удалить аккаунт	Аутентиф.
Управление доступом (только админ)
Метод	Endpoint	Описание
GET/POST	/api/auth/admin/roles/	Список/создание ролей
GET	/api/auth/admin/roles/{id}/	Детали роли
GET/POST	/api/auth/admin/permissions/	Список/создание разрешений
GET/POST	/api/auth/admin/users/{id}/roles/	Управление ролями пользователя
GET/POST	/api/auth/admin/roles/{id}/permissions/	Управление разрешениями роли
Бизнес-объекты
Метод	Endpoint	Описание	Требуемые права
GET	/api/business/projects/	Список проектов	project:read
GET	/api/business/projects/{id}/	Детали проекта	project:read
POST	/api/business/projects/create/	Создание проекта	project:write
GET	/api/business/tasks/	Список задач	task:read
GET	/api/business/documents/	Список документов	document:read

 Использование API

1. Регистрация пользователя
bash
curl -X POST http://localhost:8000/api/auth/register/ \
  -H "Content-Type: application/json" \
  -d '{
    "email": "user@example.com",
    "first_name": "John",
    "last_name": "Doe",
    "password": "securepassword",
    "password_confirm": "securepassword"
  }'

2. Вход в систему
bash
curl -X POST http://localhost:8000/api/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{
    "email": "developer@company.com",
    "password": "developer123"
  }'
Ответ:

json
{
  "token": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9...",
  "user": {
    "id": 3,
    "email": "developer@company.com",
    "first_name": "Software",
    "last_name": "Developer"
  }
}

3. Доступ к защищенным ресурсам
bash
curl -X GET http://localhost:8000/api/business/projects/ \
  -H "Authorization: Bearer <your-jwt-token>"

4. Проверка прав доступа
bash
# Успешный доступ (есть права)
curl -X GET http://localhost:8000/api/business/projects/ \
  -H "Authorization: Bearer <token>"

# Ошибка 401 - не аутентифицирован
curl -X GET http://localhost:8000/api/business/projects/

# Ошибка 403 - нет прав
curl -X POST http://localhost:8000/api/business/projects/create/ \
  -H "Authorization: Bearer <viewer-token>"

Примеры сценариев использования
Сценарий 1: Разработчик работает с задачами
Вход как developer@company.com

Получение списка задач ✅ (имеет task:read)

Создание новой задачи ✅ (имеет task:write)

Просмотр проектов ✅ (имеет project:read)

Создание проекта ❌ (нет project:write)

Сценарий 2: Менеджер управляет проектами
Вход как manager@company.com

Просмотр проектов ✅

Создание проекта ✅

Просмотр задач ✅

Удаление проекта ❌ (нет project:delete)

Сценарий 3: Наблюдатель только просматривает
Вход как viewer@company.com

Просмотр проектов ✅

Просмотр задач ✅

Создание проекта ❌

Обновление задач ❌

🔧 Расширение системы
Добавление нового типа ресурса
Добавьте тип ресурса в core/models.py:

python
RESOURCE_TYPES = [
    # ...
    ('report', 'Report'),
]
Создайте разрешения через админку или API

Используйте декоратор в views:

python
@permission_required('report', 'read')
def report_list(request):
    # ваша логика
Создание кастомных проверок
python
from core.permissions import PermissionChecker

def custom_view(request):
    if PermissionChecker.has_permission(request.user, 'project', 'manage', project_id=1):
        # специальная логика для управления конкретным проектом
        pass

Тестирование
Запуск тестов:

bash
python manage.py test core
python manage.py test business
Структура тестов:

test_models.py - тесты моделей

test_views.py - тесты API endpoints

test_permissions.py - тесты системы прав

Структура проекта
text
auth_system/
├── core/                 # Основное приложение
│   ├── models.py        # Модели пользователей, ролей, разрешений
│   ├── views.py         # API endpoints аутентификации
│   ├── permissions.py   # Логика проверки прав
│   └── auth_decorators.py # Декораторы контроля доступа
├── business/            # Mock бизнес-логика
│   ├── views.py         # API для проектов, задач, документов
│   └── mock_data.py     # Тестовые данные
└── docs/               # Документация

Устранение неполадок
Ошибка подключения к базе данных
Проверьте настройки в .env

Убедитесь, что PostgreSQL запущен

Проверьте права пользователя базы данных

Ошибки миграции
bash
python manage.py makemigrations
python manage.py migrate
Проблемы с токенами
Проверьте формат заголовка Authorization: Bearer <token>

Убедитесь, что токен не истек (7 дней по умолчанию)

Лицензия
Этот проект лицензирован под MIT License.


Вклад в проект
Форкните репозиторий

Создайте ветку для функции (git checkout -b feature/amazing-feature)
Закоммитьте изменения (git commit -m 'Add amazing feature')
Запушьте в ветку (git push origin feature/amazing-feature)
Откройте Pull Request

Поддержка
По вопросам и предложениям создавайте issue в репозитории проекта.

Примечание: Это демонстрационная система для изучения принципов аутентификации и авторизации. В production среде рекомендуется использовать проверенные решения и дополнительные меры безопасности.
