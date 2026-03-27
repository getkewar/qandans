from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static


urlpatterns = [

    # admin panel
    path('admin/', admin.site.urls),

    # accounts app (login, register, profile)
    path('accounts/', include('accounts.urls')),

    # question system
    path('', include('questions.urls')),

    # tags
    path('tags/', include('tags.urls')),

    # notifications
    path('notifications/', include('notifications.urls')),
]


# serve media files during development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)