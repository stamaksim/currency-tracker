"""
Django settings for config project.

This configuration is intended for development purposes.
"""

from pathlib import Path

# Base directory of the project
BASE_DIR = Path(__file__).resolve().parent.parent


# ========================
# SECURITY & DEBUG
# ========================

# NOTE: In production, keep the secret key secure and do not expose it
SECRET_KEY = "django-insecure-exk)!iu6*2a-q$ted=j@!g#!dy)y*8rne=x6v29^zw$7)#9m0)"

# Debug mode should be disabled in production
DEBUG = True

# Allowed hosts for the application
ALLOWED_HOSTS = []


# ========================
# APPLICATIONS
# ========================

INSTALLED_APPS = [
    # Django core apps
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    # Third-party apps
    "rest_framework",
    "drf_spectacular",
    # Local apps
    "currency",
]


# ========================
# MIDDLEWARE
# ========================

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]


ROOT_URLCONF = "config.urls"


# ========================
# TEMPLATES
# ========================

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ],
        },
    },
]


WSGI_APPLICATION = "config.wsgi.application"


# ========================
# DATABASE
# ========================

# SQLite is used for development.
# PostgreSQL is recommended for production.
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": BASE_DIR / "db.sqlite3",
    }
}


# ========================
# AUTH VALIDATION
# ========================

AUTH_PASSWORD_VALIDATORS = [
    {
        "NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator",
    },
    {
        "NAME": "django.contrib.auth.password_validation.MinimumLengthValidator",
    },
    {
        "NAME": "django.contrib.auth.password_validation.CommonPasswordValidator",
    },
    {
        "NAME": "django.contrib.auth.password_validation.NumericPasswordValidator",
    },
]


# ========================
# INTERNATIONALIZATION
# ========================

LANGUAGE_CODE = "en-us"

TIME_ZONE = "UTC"

USE_I18N = True

USE_TZ = True


# ========================
# STATIC FILES
# ========================

STATIC_URL = "static/"


# ========================
# DRF CONFIGURATION
# ========================

# Use drf-spectacular for OpenAPI schema generation
REST_FRAMEWORK = {
    "DEFAULT_SCHEMA_CLASS": "drf_spectacular.openapi.AutoSchema",
}


# ========================
# SWAGGER / OPENAPI
# ========================

SPECTACULAR_SETTINGS = {
    "TITLE": "Currency Tracker API",
    "DESCRIPTION": "API for tracking currency exchange rates",
    "VERSION": "1.0.0",
}


# ========================
# CELERY CONFIGURATION
# ========================

# Redis broker for background tasks
CELERY_BROKER_URL = "redis://127.0.0.1:6379/0"

# Serialization settings
CELERY_ACCEPT_CONTENT = ["json"]
CELERY_TASK_SERIALIZER = "json"
