"""Showcase settings. No security on purpose (no CSRF, fixed key, weak hashing): never use with real data."""
import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
ON_VERCEL = any(k in os.environ for k in ('VERCEL', 'VERCEL_ENV', 'AWS_LAMBDA_FUNCTION_NAME'))

SECRET_KEY = 'showcase-only-not-a-secret'
DEBUG = not ON_VERCEL
ALLOWED_HOSTS = ['*']

INSTALLED_APPS = [
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'market',
]
MIDDLEWARE = [
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
]
ROOT_URLCONF = 'hmsp.urls'
WSGI_APPLICATION = 'hmsp.wsgi.application'
TEMPLATES = [{
    'BACKEND': 'django.template.backends.django.DjangoTemplates',
    'DIRS': [BASE_DIR / 'templates'],
    'OPTIONS': {'context_processors': [
        'django.template.context_processors.request',
        'django.contrib.auth.context_processors.auth',
        'django.contrib.messages.context_processors.messages',
    ]},
}]
# shortcut: on Vercel only /tmp is writable, so data resets when the server restarts; use Postgres to keep it
DATABASES = {'default': {'ENGINE': 'django.db.backends.sqlite3',
                         'NAME': '/tmp/hmsp.sqlite3' if ON_VERCEL else BASE_DIR / 'db.sqlite3'}}
SESSION_ENGINE = 'django.contrib.sessions.backends.signed_cookies'
AUTH_USER_MODEL = 'market.User'
PASSWORD_HASHERS = ['django.contrib.auth.hashers.MD5PasswordHasher']
LOGIN_URL = 'login'
TIME_ZONE = 'Africa/Cairo'
STATIC_URL = '/static/'
STATICFILES_DIRS = [BASE_DIR / 'static']
STATIC_ROOT = BASE_DIR / 'staticfiles'
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'
