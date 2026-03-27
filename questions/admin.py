from django.contrib import admin
from .models import Question, Answer, Vote


# question admin
class QuestionAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'votes', 'created_at')


# answer admin
class AnswerAdmin(admin.ModelAdmin):
    list_display = ('question', 'author', 'votes', 'created_at')


# vote admin
class VoteAdmin(admin.ModelAdmin):
    list_display = ('user', 'vote_type', 'created_at')


# register models
admin.site.register(Question, QuestionAdmin)
admin.site.register(Answer, AnswerAdmin)
admin.site.register(Vote, VoteAdmin)