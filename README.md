# Little Lemon Booking System

Django + MySQL full-stack restaurant booking system for the Little Lemon website. Built as part of the Meta Full Stack Developer Coursera course.

## Tech Stack

- **Backend:** Django (Python)
- **Database:** MySQL
- **Frontend:** HTML, CSS, JavaScript (Fetch API)
- **Virtual Env:** Pipenv

## Setup

```bash
cd littlelemon
pipenv install
pipenv shell
```

Update MySQL credentials in `littlelemon/settings.py`, then:

```bash
python manage.py makemigrations
python manage.py migrate
python manage.py runserver
```

## URLs

- Booking form: http://127.0.0.1:8000/book/
- All reservations (JSON): http://127.0.0.1:8000/reservations/
- Filter by date: http://127.0.0.1:8000/bookings/?date=YYYY-MM-DD

## Project Structure

- `littlelemon/` — Django project settings and URLs
- `restaurant/` — Booking app (models, views, templates)
