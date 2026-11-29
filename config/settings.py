import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

SECRET_KEY = os.environ.get("SECRET_KEY", "dev-only-change-me")
DEBUG = os.environ.get("DEBUG", "True") == "True"
ALLOWED_HOSTS = os.environ.get("ALLOWED_HOSTS", "localhost,127.0.0.1,.up.railway.app").split(",")
CSRF_TRUSTED_ORIGINS = [
    o for o in os.environ.get("CSRF_TRUSTED_ORIGINS", "https://*.up.railway.app").split(",") if o
]

INSTALLED_APPS = [
    "django.contrib.staticfiles",
    "event",
]

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "whitenoise.middleware.WhiteNoiseMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]

ROOT_URLCONF = "config.urls"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [],
        "APP_DIRS": True,
        "OPTIONS": {"context_processors": ["django.template.context_processors.request"]},
    }
]

WSGI_APPLICATION = "config.wsgi.application"

# No database needed: the page is static and registration goes to a Google Form.
DATABASES = {}

LANGUAGE_CODE = "en"
TIME_ZONE = "Africa/Tunis"
USE_I18N = False
USE_TZ = True

STATIC_URL = "static/"
STATIC_ROOT = BASE_DIR / "staticfiles"
STORAGES = {
    "staticfiles": {"BACKEND": "whitenoise.storage.CompressedManifestStaticFilesStorage"},
}

# Event settings (override with environment variables on Railway)
REGISTRATION_URL = os.environ.get("REGISTRATION_URL", "https://forms.gle/REPLACE_ME")
TRAINING_URL = os.environ.get("TRAINING_URL", "https://forms.gle/REPLACE_ME_TRAINING")
KIT_URL = os.environ.get("KIT_URL", "https://forms.gle/REPLACE_ME_KIT")
EVENT_DATE_ISO =os.environ.get("EVENT_DATE_ISO", "2027-03-20T09:00:00+01:00")
