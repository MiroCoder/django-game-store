# Django Game Store

[![CI](https://github.com/MiroCoder/django-game-store/actions/workflows/ci.yml/badge.svg)](https://github.com/MiroCoder/django-game-store/actions/workflows/ci.yml)

Django web application for browsing a video-game catalog, purchasing games and managing a personal game library.

## Screenshots

### Store
![Games Screenshot](screenshots/games.png)

### User Profile
![Profile Screenshot](screenshots/profile.png)

### Admin Panel
![Admin Screenshot](screenshots/admin.png)

## Features

- Browse games with covers, genres, release dates and prices
- Search by name, genre or company
- Submit and update reviews for games in your library; view average ratings
- Add and remove games from a personal library (simulated purchases; no payments)
- User profiles and authentication
- Django Admin for games and users
- Image uploads for game covers

## Tech Stack

- Python
- Django
- Django ORM
- SQLite
- Pillow
- HTML / CSS

## Run Locally

```bash
git clone https://github.com/MiroCoder/django-game-store.git
cd django-game-store
python -m venv .venv
```

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Open:

```text
http://127.0.0.1:8000
```

Admin:

```text
http://127.0.0.1:8000/admin/
```

## Media

Game covers are handled through Django `ImageField` and stored under `media/` during local development.

## Project Structure

```text
mainapp/         # Models, forms, views, templates and static files
video_games/     # Django project configuration
media/           # Demo/uploaded game covers
screenshots/     # README previews
manage.py
requirements.txt
```

## Tests

Run `python manage.py test` to verify review validation and authenticated library mutations. CI runs Django system checks, migrations and the test suite.

## Author

[Miroslav Nekhaev / MiroCoder](https://github.com/MiroCoder)
