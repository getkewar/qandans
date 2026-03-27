import os
from django.core.wsgi import get_wsgi_application

# set default settings file
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'qandans.settings')

# WSGI application
application = get_wsgi_application()