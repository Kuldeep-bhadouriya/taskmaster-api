# TaskMaster API

A simple **Task Management REST API** built with **Django** and **Django REST Framework** using **JWT authentication**.

## Features

- User authentication with JSON Web Tokens (JWT)
- Each user can create and manage their own tasks
- CRUD operations for tasks (Create, Read, Update, Delete)
- Filter tasks by `status` and `priority`
- Task statistics endpoint (`/api/tasks/stats/`)
- PostgreSQL-ready configuration for production

## Tech Stack

- Python
- Django
- Django REST Framework (DRF)
- djangorestframework-simplejwt
- SQLite (development)
- PostgreSQL (production-ready)

## API Endpoints

### Auth

- `POST /api/auth/token/` – Obtain access & refresh tokens
- `POST /api/auth/token/refresh/` – Refresh access token

### Tasks

All task endpoints require `Authorization: Bearer <access_token>` header.

- `GET /api/tasks/` – List authenticated user's tasks
- `POST /api/tasks/` – Create a new task
- `GET /api/tasks/{id}/` – Retrieve a task
- `PUT /api/tasks/{id}/` – Update a task
- `PATCH /api/tasks/{id}/` – Partially update a task
- `DELETE /api/tasks/{id}/` – Delete a task
- `GET /api/tasks/stats/` – Get basic stats (total, pending, in_progress, completed)

You can also filter tasks:

- `GET /api/tasks/?status=pending`
- `GET /api/tasks/?priority=high`

## Getting Started

```bash
git clone https://github.com/Kuldeep-bhadouriya/taskmaster-api.git
cd taskmaster-api

python3 -m venv venv
# Linux/Mac
source venv/bin/activate
# Windows
# venv\Scripts\activate

pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

The API will be available at `http://127.0.0.1:8000/`

## Environment Variables (for PostgreSQL)

You can use a `.env` file for production:

- `POSTGRES_DB`
- `POSTGRES_USER`
- `POSTGRES_PASSWORD`
- `POSTGRES_HOST`
- `POSTGRES_PORT`

## Testing the API

### 1. Get JWT Token

```bash
POST http://127.0.0.1:8000/api/auth/token/
Content-Type: application/json

{
  "username": "yourusername",
  "password": "yourpassword"
}
```

Response:
```json
{
  "access": "jwt-access-token",
  "refresh": "jwt-refresh-token"
}
```

### 2. Create a Task

```bash
POST http://127.0.0.1:8000/api/tasks/
Authorization: Bearer <access_token>
Content-Type: application/json

{
  "title": "Finish DRF project",
  "description": "Create Task Management API for internship",
  "status": "pending",
  "priority": "high",
  "due_date": "2025-12-31"
}
```

### 3. Get All Tasks

```bash
GET http://127.0.0.1:8000/api/tasks/
Authorization: Bearer <access_token>
```

### 4. Get Task Statistics

```bash
GET http://127.0.0.1:8000/api/tasks/stats/
Authorization: Bearer <access_token>
```

## Project Structure

```
taskmaster-api/
├── core/                   # Django project settings
│   ├── __init__.py
│   ├── settings.py        # Configuration
│   ├── urls.py            # Main URL routing
│   ├── asgi.py
│   └── wsgi.py
├── tasks/                  # Tasks app
│   ├── migrations/
│   ├── __init__.py
│   ├── models.py          # Task model
│   ├── serializers.py     # Task serializer
│   ├── views.py           # Task viewset
│   ├── permissions.py     # Custom permissions
│   ├── urls.py            # Task URL routing
│   └── admin.py
├── manage.py
├── requirements.txt
├── README.md
└── db.sqlite3
```

## License

This project is for learning and portfolio purposes.

## Author

Kuldeep Bhadouriya
