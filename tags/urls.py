from django.urls import path
from . import views


urlpatterns = [

    # list all tags
    path('', views.tag_list, name='tag_list'),

    # questions under a tag
    path('<str:tag_name>/', views.tag_detail, name='tag_detail'),
]