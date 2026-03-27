from django.urls import path
from . import views


urlpatterns = [

    # register
    path('register/', views.register_view, name='register'),

    # login
    path('login/', views.login_view, name='login'),

    # logout
    path('logout/', views.logout_view, name='logout'),

    # profile page
    path('profile/', views.profile_view, name='profile'),

    # edit profile
    path('edit-profile/', views.edit_profile, name='edit_profile'),
]