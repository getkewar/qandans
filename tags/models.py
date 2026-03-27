from django.db import models


# tag model for question categories
class Tag(models.Model):

    # tag name
    name = models.CharField(max_length=50, unique=True)

    # optional description
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name