# KanMind

[🇩🇪 Deutsche Version](README_DE.MD)

## Description

This project was developed as a learning project to gain practical experience in developing a web application using Django and Django REST Framework. The primary focus is on building a REST API, implementing token-based authentication, and handling HTTP requests.

The project provides a Django-based REST API that enables communication between a frontend and the backend. A provided frontend is used to demonstrate the API by interacting with the implemented endpoints. The main focus of this project is the development and implementation of the backend.

The API was implemented using Django REST Framework and uses `rest_framework.authentication.TokenAuthentication` to authenticate protected endpoints.


to the website: [KanMind](https://leonard-fritzmann.developerakademie.net/kanmind/index.html)

---

# Features

* REST API based on Django REST Framework
* Token-based authentication using `rest_framework.authtoken`
* Uses Django REST Framework `TokenAuthentication`
* SQLite database for local development
* Modular Django project structure with custom Django apps
* Extensible API structure using Django Views and URL routing

---

# Technologies

| Technology            | Version             |
| --------------------- | ------------------- |
| Python                | 3.13.3              |
| Django                | 6.0.6               |
| Django REST Framework | 3.17.1              |
| Django Cors Headers   | 4.9.0               |
| Database              | SQLite3             |
| Authentication        | TokenAuthentication |

---

# Requirements

The following software is required:

* Python 3.13.3 or later
* pip
* Git

The project was developed on Windows.

Since this is a Django Web API, the application should generally run on other operating systems that support Python.

Supported operating systems include:

* Windows
* Linux
* macOS

---

# Installation

## 1. Clone the repository

Clone the repository:

```bash
git clone [REPOSITORY_URL]
```

Navigate to the project directory:

```bash
cd [PROJECT_DIRECTORY]
```

---

## 2. Create a virtual environment

It is recommended to use a Python virtual environment.

Create the virtual environment:

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

Activate it on Linux/macOS:

```bash
source venv/bin/activate
```

---

## 3. Install dependencies

Install the required Python packages:

```bash
pip install -r requirements.txt
```

---

# Project Configuration

## Environment Variables

No additional environment variables are currently required.

The existing `.env` file is currently empty and does not contain any project-specific configuration.

---

# Django Apps

The project uses the following Django apps:

| App          | Description                                                                          |
| ------------ | ------------------------------------------------------------------------------------ |
| `auth_app`   | Provides API endpoints for user registration, login, and token-based authentication. |
| `kanban_app` | Provides API endpoints for board, task, and comment.                                 |

Additionally, the following Django components are used:

* `rest_framework`
* `rest_framework.authtoken`

---

# Database

The project uses Django's default SQLite database.

SQLite is used because this project is intended as a learning project and currently has no requirements for an external or production-oriented database.

The database is managed locally through the following file:

```
db.sqlite3
```

---

# Migrations

Migrations manage changes to the database schema.

Current status:

* No custom database migrations currently exist.

Whenever Django models are created or modified, new migrations must be generated.

Create new migrations:

```bash
python manage.py makemigrations
```

Apply migrations:

```bash
python manage.py migrate
```

---

# Create a Superuser

To access the Django Admin interface, create an administrator account:

```bash
python manage.py createsuperuser
```

The admin interface will then be available at:

```
admin/
```

---

# Start the Development Server

Start the local development server with:

```bash
python manage.py runserver
```

By default, the application is available at:

```
http://127.0.0.1:8000/
```

---

# Authentication

The API uses token-based authentication.

Django REST Framework module used:

```
rest_framework.authtoken
```

Authentication method:

```
rest_framework.authentication.TokenAuthentication
```

Protected API requests must include a valid authentication token in the request header.

Example:

```http
Authorization: Token [USER_TOKEN]
```

---

# API Endpoints

The application provides the following API endpoints:

| No. | Method   | Endpoint                              | Name                   | Description                                                          |
| --- | -------- | ------------------------------------- | ---------------------- | -------------------------------------------------------------------- |
| 1   | POST     | `api/registration/`                   | registration           | Register User                                                        |
| 2   | POST     | `api/login/`                          | login                  | Log in user                                                          |
| 3   | GET      | `api/boards/`                         | board-list             | Retrieves all boards                                                 |
| 4   | POST     | `api/boards/`                         | board-list             | Creates a new board                                                  |
| 5   | GET      | `api/boards/<pk>/`                    | board-detail           | Returns the data of a single board                                   | 
| 6   | PATCH    | `api/boards/<pk>/`                    | board-detail           | Updates an existing board                                            |
| 7   | DELETE   | `api/boards/<pk>/`                    | board-detail           | Deletes a board                                                      |
| 8   | GET      | `api/email-check/`                    | email-check            | Outputs the user with the email                                      |
| 9   | GET      | `api/tasks/assigned-to-me/`           | tasks-assigned-list    | Retrieves all boards for which the user is entered as an assignee    |
| 10  | GET      | `api/tasks/reviewing/`                | tasks-reviewing-list   | Retrieves all boards for which the user is entered as a reviewer     |
| 11  | POST     | `api/tasks/`                          | task-list              | Creates a new task                                                   |
| 12  | PATCH    | `api/tasks/<pk>/`                     | task-detail            | Updates an existing task                                             |
| 13  | DELETE   | `api/tasks/<pk>/`                     | task-detail            | Deletes a task                                                       |
| 14  | GET      | `api/tasks/<task_id>/comments/`       | task-comment-list      | Retrieves all comments                                               |
| 15  | POST     | `api/tasks/<task_id>/comments/`       | task-comment-list      | Creates a new comment                                                |
| 16  | DELETE   | `api/tasks/<task_id>/comments/<pk>/`  | task-comment-detail    | Deletes a comment                                                    |

---

# Project Structure

```
KanMind
│
├── .gitignore
├── manage.py
├── db.sqlite3
├── requirements.txt
│
├── core
│   ├── settings.py
│   └── urls.py
│
├── auth_app
│   ├── models.py
|   ├── admin.py
│   ├── migrations/
|   └── api
|       ├── serializers.py
|       ├── urls.py
|       └── views.py
│
└── kanban_app
    ├── models.py
    ├── admin.py
    ├── migrations/
    └── api
        ├── permissions.py
        ├── serializers.py
        ├── urls.py
        └── views.py

```

---

# Tests

No automated tests are currently available.

If tests are added in the future, they can be executed using:

```bash
python manage.py test
```

---

# Django Management Commands

No custom Django management commands have been implemented.

---

# Deployment

No production deployment has been configured.

The project is currently running in a local development environment.

---

# Security Notes

This project is currently in a development environment and is intended for learning and demonstration purposes.

If the project is further developed into a publicly accessible application, the following aspects should be considered:

* Secure management of the `SECRET_KEY`
* Proper configuration of `ALLOWED_HOSTS`
* Enabling HTTPS
* Reviewing the database choice
* Secure handling of authentication tokens

---

# Development Notes

When making changes to Django models, new migrations must be created and applied.

1. Create new migrations:

```bash
python manage.py makemigrations
```

2. Apply migrations:

```bash
python manage.py migrate
```

No custom automated tests have been implemented yet.

If tests are added in the future, they can be executed with:

```bash
python manage.py test
```

---

# Notable Features

* REST API architecture using Django REST Framework
* Uses Django REST Framework Views (`generics` and `APIView`)
* Token-based authentication via `rest_framework.authtoken`
* SQLite database for local development
* Modular project structure with custom Django apps
* API endpoints implemented using Django URL routing and DRF Views

---

# License

© 2026 Leonard Fritzmann

All rights reserved.

This project is intended solely for learning and portfolio purposes. Use, reproduction, or redistribution of the source code is not permitted without explicit permission.

---

# Contact

For questions or feedback:

* Email: E-Mail: contact@leonard-fritzmann.de