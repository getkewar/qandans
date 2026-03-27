from pathlib import Path

# base directory of project
BASE_DIR = Path(__file__).resolve().parent.parent


# security key (change in production)
SECRET_KEY = 'django-insecure-devconnect-secret-key'

# debug mode
DEBUG = True

ALLOWED_HOSTS = []


# installed applications
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',

    # project apps
    'accounts',
    'questions',
    'tags',
    'notifications',
    'moderation',
]


# middleware
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]


# main urls file
ROOT_URLCONF = 'qandans.urls'


# templates configuration
TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'templates'],  # templates folder
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
                'notifications.context_processors.notification_count',
                
            ],
        },
    },
]


# wsgi application
WSGI_APPLICATION = 'qandans.wsgi.application'


# database (SQLite)
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}


# password validation
AUTH_PASSWORD_VALIDATORS = [
    {
        'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',
    },
]


# language and timezone
LANGUAGE_CODE = 'en-us'
TIME_ZONE = 'UTC'

USE_I18N = True
USE_TZ = True


# static files (css, js)
STATIC_URL = '/static/'
STATICFILES_DIRS = [
    BASE_DIR / "static"
]


# media files (profile pictures)
MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / "media"


# default primary key
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'


# login redirect
LOGIN_REDIRECT_URL = '/'
LOGOUT_REDIRECT_URL = '/'
LOGIN_URL = '/accounts/login/'