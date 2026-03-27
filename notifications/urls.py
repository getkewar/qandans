from django.urls import path
from . import views


urlpatterns = [

    # notifications page
    path('', views.notifications_list, name='notifications'),
]