from django.urls import path
from . import views

urlpatterns = [

    path('', views.home, name='home'),

    path('ask/', views.ask_question, name='ask_question'),

    path('question/<int:question_id>/', views.question_detail, name='question_detail'),

    path('answer/<int:question_id>/', views.post_answer, name='post_answer'),

    path('upvote/<int:answer_id>/', views.upvote_answer, name='upvote_answer'),

    path('downvote/<int:answer_id>/', views.downvote_answer, name='downvote_answer'),

    path('accept/<int:answer_id>/', views.accept_answer, name='accept_answer'),

    path('comment/<int:answer_id>/', views.add_comment, name='add_comment'),
]