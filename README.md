# Flask Auth Demo

> Учебное Flask-приложение с регистрацией и входом через MySQL.
>
> Educational Flask app with registration and login backed by MySQL.

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=flat-square&logo=python&logoColor=white)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-3.1-000000?style=flat-square&logo=flask&logoColor=white)](https://flask.palletsprojects.com/)
[![MySQL](https://img.shields.io/badge/MySQL-8-4479A1?style=flat-square&logo=mysql&logoColor=white)](https://www.mysql.com/)
[![CI](https://github.com/isqra/Flask-Project/actions/workflows/ci.yml/badge.svg)](https://github.com/isqra/Flask-Project/actions/workflows/ci.yml)

## About / О проекте

A small educational project for practicing Flask routing, Jinja2 templates, form handling, sessions and raw SQL access to MySQL through PyMySQL. The app has three pages: home, registration and login.

Небольшой учебный проект для практики маршрутизации Flask, шаблонов Jinja2, обработки форм, сессий и работы с MySQL через PyMySQL. В приложении три страницы: главная, регистрация и вход.

## Features / Возможности

- **Регистрация** — проверка пустых полей и уникальности email.
- **Вход** — проверка email/пароля по таблице `users`.
- **Сессии** — после регистрации email сохраняется в `session`.
- **Шаблоны Jinja2** — отдельные страницы для home, login, register и profile.
- **Демо-данные** — `db.sql` создаёт базу, таблицу и тестового пользователя.
- **Примеры Python** — `print_examples()` при старте показывает работу со списками, словарями, множествами, кортежами и comprehensions.

## Tech stack / Стек

| Layer | Technology |
| --- | --- |
| Language | Python 3.10+ |
| Framework | Flask 3 |
| Templates | Jinja2 |
| Database | MySQL 8 |
| DB driver | PyMySQL |

## Project structure / Структура

```text
.
├── core.py             # Flask app and routes
├── databases.py        # Database class (PyMySQL)
├── db.sql              # Schema and demo user
├── templates/
│   ├── index.html
│   ├── login.html
│   ├── register.html
│   └── profile.html
├── requirements.txt
└── .github/workflows/ci.yml
```

## Quick start / Быстрый старт

### 1. Clone and install / Клонирование и зависимости

```bash
git clone https://github.com/isqra/Flask-Project.git
cd Flask-Project

python -m venv .venv

# Windows
.venv\Scripts\activate

# Linux / macOS
source .venv/bin/activate

pip install -r requirements.txt
```

### 2. Create the database / Создание базы

```bash
mysql -u root -p < db.sql
```

В PowerShell перенаправление `<` не поддерживается, используйте один из вариантов:

```powershell
Get-Content db.sql | mysql -u root -p
```

```text
mysql -u root -p
SOURCE db.sql;
```

Скрипт создаёт базу `flask_auth`, таблицу `users` и демо-пользователя:

| Email | Password |
| --- | --- |
| `test@example.com` | `password123` |

### 3. Configure the connection / Настройка подключения

Параметры подключения заданы в конце `core.py`:

```python
db = Database('localhost', 'root', 'root', 'flask_auth')
```

Замените `root` / `root` на свои MySQL-пользователя и пароль, если они отличаются.

### 4. Run / Запуск

```bash
python core.py
```

Приложение будет доступно по адресу <http://127.0.0.1:15000>.

> Важно: запускайте именно `python core.py`. При `flask run` объект `db` не создаётся, потому что подключение инициализируется в блоке `if __name__ == '__main__'`.

## Routes / Маршруты

| Method | Route | Description |
| --- | --- | --- |
| `GET` | `/` | Главная страница |
| `GET` | `/login` | Форма входа |
| `POST` | `/login` | Проверка email и пароля |
| `GET` | `/register` | Форма регистрации |
| `POST` | `/register` | Создание пользователя |

## Known limitations / Ограничения

Проект учебный и **не предназначен для production**:

- пароли хранятся в открытом виде — нет хеширования (например, `werkzeug.security`);
- `app.secret_key` — заглушка `change-me`;
- логин и пароль MySQL захардкожены в `core.py`;
- приложение запускается с `debug=True` на `0.0.0.0`;
- нет CSRF-защиты, выхода из системы и нормальной обработки ошибок БД;
- после успешного входа возвращается текст `Successful login`, а не отдельная страница;
- тестов нет, CI проверяет только синтаксис.

## License / Лицензия

[MIT](LICENSE) © 2026 jcode (isqra)
