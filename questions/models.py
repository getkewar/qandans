from django.db import models

# Create your models here.
from django.db import models
from django.contrib.auth.models import User
from tags.models import Tag


# question model
class Question(models.Model):

    # user who asked the question
    author = models.ForeignKey(User, on_delete=models.CASCADE)

    # question title
    title = models.CharField(max_length=255)

    # detailed description
    description = models.TextField()

    # optional code snippet
    code_snippet = models.TextField(blank=True)

    # tags for technology
    tags = models.ManyToManyField(Tag)

    # vote count
    votes = models.IntegerField(default=0)

    # accepted answer
    accepted_answer = models.ForeignKey(
        'Answer',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='accepted_for'
    )

    # time created
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title



# answer model
class Answer(models.Model):

    question = models.ForeignKey(Question, on_delete=models.CASCADE)

    author = models.ForeignKey(User, on_delete=models.CASCADE)

    content = models.TextField()

    code_snippet = models.TextField(blank=True)   # ADD THIS

    votes = models.IntegerField(default=0)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Answer by {self.author.username}"



# vote model
class Vote(models.Model):

    VOTE_TYPE = (
        ('up', 'Upvote'),
        ('down', 'Downvote'),
    )

    user = models.ForeignKey(User, on_delete=models.CASCADE)

    question = models.ForeignKey(
        Question,
        on_delete=models.CASCADE,
        null=True,
        blank=True
    )

    answer = models.ForeignKey(
        Answer,
        on_delete=models.CASCADE,
        null=True,
        blank=True
    )

    vote_type = models.CharField(max_length=4, choices=VOTE_TYPE)

    created_at = models.DateTimeField(auto_now_add=True)

    
class Comment(models.Model):

    answer = models.ForeignKey(
        Answer,
        on_delete=models.CASCADE,
        related_name="comments"
    )

    author = models.ForeignKey(User, on_delete=models.CASCADE)

    content = models.TextField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Comment by {self.author.username}"