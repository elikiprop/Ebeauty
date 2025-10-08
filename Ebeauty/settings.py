"""
Django settings for Ebeauty project.
"""

import os
from pathlib import Path

# -------------------------
# Authentication Redirects
# -------------------------
LOGIN_URL = '/login/'
LOGIN_REDIRECT_URL = '/homepage'
LOGOUT_REDIRECT_URL = '/goodbye/'

# -------------------------
# Base Directory
# -------------------------
BASE_DIR = Path(__file__).resolve().parent.parent

# -------------------------
# Security & Debug
# -------------------------
SECRET_KEY = 'django-insecure-@*qf&+0wo1_mm+x*(6o6sd#&5t4$y+z_^iojjhv_mf0kod&b41'
DEBUG = True
ALLOWED_HOSTS = []

# -------------------------
# Installed Apps
# -------------------------
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'Estore',
    'django_daraja',
]

# -------------------------
# Middleware
# -------------------------
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

# -------------------------
# URL and WSGI
# -------------------------
ROOT_URLCONF = 'Ebeauty.urls'
WSGI_APPLICATION = 'Ebeauty.wsgi.application'

# -------------------------
# Templates
# -------------------------
TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'templates'],  # optional custom templates folder
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

# -------------------------
# Database (SQLite)
# -------------------------
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

# -------------------------
# Custom User Model
# -------------------------
AUTH_USER_MODEL = 'Estore.User'

# -------------------------
# Password Validators
# -------------------------
AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator'},
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator'},
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator'},
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator'},
]

# -------------------------
# Internationalization
# -------------------------
LANGUAGE_CODE = 'en-us'
TIME_ZONE = 'Africa/Nairobi'
USE_I18N = True
USE_TZ = True

# -------------------------
# Static & Media Files
# -------------------------
STATIC_URL = '/static/'
STATICFILES_DIRS = [BASE_DIR / 'static']  # optional folder for your static files
STATIC_ROOT = BASE_DIR / 'staticfiles'    # for production

MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'           # your uploaded product images will go here

# -------------------------
EMAIL_HOST = 'smtp.gmail.com'
EMAIL_PORT = 587
EMAIL_USE_TLS = True
EMAIL_HOST_USER = 'elikiprop42@gmail.com'
EMAIL_HOST_PASSWORD = 'qkdg vhqp ejet xwzl'  # Use the app password here


# -------------------------
# Mpesa Configuration
# -------------------------
MPESA_ENVIRONMENT = 'sandbox'
MPESA_CONSUMER_KEY = 'xNA0JUZwKeQd0xMq9lMLn1pauhlKx0dGGE7Os4zdAOXvAE58'
MPESA_CONSUMER_SECRET = 'mGSPslhI8ml0jYIXrJQB6Ku4QYMmOyDTYEcIozuIleGTnzoighyQjUmvPnGE9Hwk'
MPESA_SHORTCODE = '174379'
MPESA_EXPRESS_SHORTCODE = '174379'
MPESA_SHORTCODE_TYPE = 'paybill'
MPESA_PASSKEY = 'bfb279f9aa9bdbcf158e97dd71a467cd2e0c893059b10f78e6b72ada1ed2c919'
MPESA_INITIATOR_USERNAME = 'testapi'
MPESA_INITIATOR_SECURITY_CREDENTIAL = 'Safaricom999!*!'

# -------------------------
# Default Auto Field
# -------------------------
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'
