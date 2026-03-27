import os
from django.core.asgi import get_asgi_application

# set default settings module
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'qandans.settings')

# ASGI application
application = get_asgi_application()