# BrickFight Tunisia: National Championship page

One-page Django site. No database needed.

## Run locally
    python -m venv .venv && source .venv/bin/activate
    pip install -r requirements.txt
    python manage.py runserver

## Edit content
- All page text: `event/content.py` (replace every [PLACEHOLDER])
- Google Form link + countdown date: env vars `REGISTRATION_URL`, `EVENT_DATE_ISO` (or defaults in `config/settings.py`)
- Styles: `event/static/event/css/style.css`

## Deploy on Railway
Push to GitHub, create a Railway project from the repo, and set the variables from `.env.example`.
The Procfile runs collectstatic and gunicorn.
