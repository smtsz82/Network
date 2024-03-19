from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    follows = models.IntegerField()
    following = models.IntegerField()
    followed_users = models.CharField(max_length=10000)

class Post(models.Model):
    # User who posted the post
    poster = models.ForeignKey(User, on_delete=models.CASCADE, related_name="posts")
    # Content of a post
    content = models.CharField(max_length=10000)
    # Date of post creation
    creation_datetime = models.DateTimeField()
    # Likes of a post
    likes = models.IntegerField()

