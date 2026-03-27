from django.db import models
from django.contrib.auth.models import User


# profile model to store extra user information
class Profile(models.Model):

    # link profile with django user
    user = models.OneToOneField(User, on_delete=models.CASCADE)

    # short bio of the user
    bio = models.TextField(blank=True)

    # profile picture
    profile_picture = models.ImageField(upload_to='profile_pictures/', blank=True, null=True)

    # reputation score
    reputation = models.IntegerField(default=0)

    # date when user joined
    join_date = models.DateTimeField(auto_now_add=True)

    # display username in admin panel
    def __str__(self):
        return self.user.username