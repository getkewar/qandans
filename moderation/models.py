from django.db import models
from django.contrib.auth.models import User
from questions.models import Question, Answer


# report model for moderation
class Report(models.Model):

    # user who reported the content
    reported_by = models.ForeignKey(User, on_delete=models.CASCADE)

    # reported question (optional)
    question = models.ForeignKey(Question, on_delete=models.CASCADE, null=True, blank=True)

    # reported answer (optional)
    answer = models.ForeignKey(Answer, on_delete=models.CASCADE, null=True, blank=True)

    # reason for report
    reason = models.TextField()

    # time of report
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Report by {self.reported_by.username}"