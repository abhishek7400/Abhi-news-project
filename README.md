# ABHI NEWS Portal

A modern, responsive Django news portal covering **News**, **Movies**, and **Sports** with a clean editorial design, dark mode, search, reader comments, newsletter subscriptions, and full Django Admin content management.

## Features

- **Editorial Front Page (`/`)**: Breaking news ticker (pausable), featured hero story, top headlines sidebar, "Most Read" ranking, section spotlights, and daily briefing newsletter signup.
- **Category Pages (`/news/`, `/movies/`, `/sports/`, `/category/<slug>/`)**: Section headers, sorting (`Latest` / `Most Read`), pagination, landscape cards for News & Sports, and 2:3 portrait poster cards for Movies.
- **Article Detail Pages (`/article/<slug>/`)**: Reading progress bar, estimated read time, atomic view counter, copy-link share button, related stories, and CSRF-protected reader comments.
- **Search (`/search/?q=...`)**: Full-text search across title, summary, content, author, and category with pagination and trending suggestions when no matches exist.
- **Newsletter Signup (`/newsletter/subscribe/`)**: Validated subscription flow with duplicate handling, Django messages fallback, and progressive-enhancement AJAX feedback.
- **Dark & Light Mode**: Persistent theme toggle with `prefers-color-scheme` detection.
- **Django Admin (`/admin/`)**: Manage categories, articles (with `is_featured` / `is_breaking` quick toggles), reader comments, and newsletter subscribers.
- **Custom Error Pages**: Styled `404` and `500` pages.

## Quick Start

```bash
pip install -r requirements.txt
python manage.py migrate
python manage.py seed_news
python manage.py runserver
```

Then open <http://127.0.0.1:8000/> in your browser.

To manage content via the admin panel, create a superuser:

```bash
python manage.py createsuperuser
```

## Running Tests

```bash
python manage.py test
```
