# CodeAlpha Event Registration System

A Django + SQLite event registration system for CodeAlpha Backend Development Task 2.

## Features
- View events and event details.
- Register users for events.
- View a user's registrations and cancel registrations.
- Prevent duplicate registrations and enforce event capacity.
- Django admin for managing events and registrations.
- JSON APIs for event list, event details, registration, viewing registrations and cancellation.

## Run locally (Windows / VS Code)

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
python manage.py makemigrations events
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Open http://127.0.0.1:8000/ . Admin: http://127.0.0.1:8000/admin/ .
Log into admin and create events before testing the public event list.

## API endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/api/events/` | List events |
| GET | `/api/events/1/` | Event details |
| POST | `/api/events/1/register/` | Register a user |
| GET | `/api/users/hans/registrations/` | View registrations |
| POST | `/api/registrations/1/cancel/` | Cancel registration |

Example JSON body for registration:

```json
{"username":"hans","email":"hans@example.com"}
```

Send to `POST http://127.0.0.1:8000/api/events/1/register/`.

## GitHub upload

Create repository `CodeAlpha_EventRegistrationSystem`, then run:

```bash
git init
git add .
git commit -m "Build CodeAlpha Event Registration System"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/CodeAlpha_EventRegistrationSystem.git
git push -u origin main
```

Replace `YOUR-USERNAME` with your GitHub username.

## Note
This is an internship learning/demo project. The public registration flow identifies users by username and email rather than production-grade login. Use secure authentication, a production secret key, `DEBUG=False`, and production hosting before public deployment.
