# Django AI News Aggregator

A Django REST Framework starter for collecting technology news from RSS/Atom feeds, exposing a searchable API, and preparing a pipeline for AI-assisted tagging and summarization.

## Stack
- Django 5.1+ and Django REST Framework
- JWT authentication (SimpleJWT)
- PostgreSQL
- Celery + Redis for background feed ingestion
- feedparser for RSS/Atom parsing

## API
- `POST /api/auth/token/` — obtain JWT tokens
- `POST /api/auth/token/refresh/` — refresh an access token
- `GET /api/articles/` — public article listing; supports `?search=` and `?source=`
- `GET/POST /api/sources/` — manage feed sources (authentication required)

## Quick start
1. Copy `.env.example` to `.env` and set a strong `SECRET_KEY`.
2. Run `docker compose up --build`.
3. Create an admin user: `docker compose exec web python manage.py createsuperuser`.
4. Add a feed source through the authenticated `/api/sources/` endpoint or Django admin.
5. Trigger ingestion from Django shell: `Source.objects.first()` then `fetch_source.delay(source.id)`.

## Roadmap
- Scheduled feed polling and retries
- Robust canonical URL/content-hash deduplication
- Article category and topic classification
- AI-generated summaries with source attribution
- Tests, pagination, API throttling, and production deployment configuration

> This repository is a development starter. Feed ingestion task is included, but scheduling, end-to-end tests, AI tagging, and summarization still need implementation and verification.
