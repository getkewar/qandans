from django.db import models
from django.contrib.auth.models import User


# notification model
class Notification(models.Model):

    # user who receives the notification
    user = models.ForeignKey(User, on_delete=models.CASCADE)

    # notification message
    message = models.CharField(max_length=255)

    # link to related content
    link = models.CharField(max_length=255, blank=True)

    # mark if notification is read
    is_read = models.BooleanField(default=False)

    # time created
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.message