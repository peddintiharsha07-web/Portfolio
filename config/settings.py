
import os
from pathlib import Path
import dj_database_url
from decouple import AutoConfig
SECURE_SSL_REDIRECT = False
BASE_DIR = Path(__file__).resolve().parent.parent

# Load .env from project root
config = AutoConfig(search_path=BASE_DIR)

# Environment
ON_VERCEL = os.environ.get("VERCEL") == "1"

# Security settings
SECRET_KEY = os.environ.get("DJANGO_SECRET_KEY") or config(
    "SECRET_KEY",
    default="django-insecure-local-development-only-change-before-deploy"
)

if ON_VERCEL and not os.environ.get("DJANGO_SECRET_KEY"):
    raise ValueError("DJANGO_SECRET_KEY missing in Vercel")

DEBUG = os.environ.get(
    "DJANGO_DEBUG",
    "0" if ON_VERCEL else str(config("DEBUG", default=True))
).strip().lower() in ("1", "true", "yes", "on")

# Allowed Hosts
_allowed_hosts = os.environ.get(
    "DJANGO_ALLOWED_HOSTS",
    config("ALLOWED_HOSTS", default="localhost,127.0.0.1,.vercel.app")
)

ALLOWED_HOSTS = [
    host.strip()
    for host in _allowed_hosts.split(",")
    if host.strip()
]

# HTTPS and security
SECURE_PROXY_SSL_HEADER = ("HTTP_X_FORWARDED_PROTO", "https")
SECURE_SSL_REDIRECT = not DEBUG
SESSION_COOKIE_SECURE = not DEBUG
CSRF_COOKIE_SECURE = not DEBUG

SECURE_HSTS_SECONDS = 31536000 if not DEBUG else 0
SECURE_HSTS_INCLUDE_SUBDOMAINS = not DEBUG

# CSRF trusted origins
_csrf_origins = os.environ.get(
    "DJANGO_CSRF_TRUSTED_ORIGINS",
    ""
)

CSRF_TRUSTED_ORIGINS = [
    origin.strip()
    for origin in _csrf_origins.split(",")
    if origin.strip()
]

# Installed Apps
INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    "portfolio",
]

# Middleware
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

# Templates
TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.debug",
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
                "portfolio.context_processors.site",
            ],
        },
    },
]

WSGI_APPLICATION = "config.wsgi.application"

# Neon PostgreSQL ONLY
DATABASE_URL = os.environ.get("DATABASE_URL") or config(
    "DATABASE_URL",
    default=""
)

if not DATABASE_URL:
    raise ValueError(
        "DATABASE_URL is missing. Configure your Neon PostgreSQL connection."
    )

DATABASES = {
    "default": dj_database_url.parse(
        DATABASE_URL,
        conn_max_age=0,
        ssl_require=True,
    )
}

DATABASES["default"]["DISABLE_SERVER_SIDE_CURSORS"] = True

# Language and timezone
LANGUAGE_CODE = "en-us"
TIME_ZONE = "Asia/Kolkata"

USE_I18N = True
USE_TZ = True

# Static files
STATIC_URL = "/static/"
STATIC_ROOT = BASE_DIR / "staticfiles"

# Uploaded images and documents are stored as binary data in Neon PostgreSQL.
MEDIA_URL = "/db-media/"

STORAGES = {
    "default": {
        "BACKEND": "portfolio.storage.PostgreSQLFileStorage",
    },
    "staticfiles": {
        "BACKEND": "django.contrib.staticfiles.storage.StaticFilesStorage",
    },
}

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"
