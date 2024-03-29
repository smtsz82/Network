from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    follows = models.IntegerField(blank=True, null=True)
    following = models.IntegerField(blank=True, null=True)
    followed_users = models.CharField(max_length=10000, blank=True, null=True)
    likes = models.CharField(max_length=10000, blank=True, null=True)

    def __str__(self):
        return f"User of name {self.username} follows {self.follows} people and is followed by {self.following}"
class Post(models.Model):
    # User who posted the post
    poster = models.ForeignKey(User, on_delete=models.CASCADE, related_name="posts")
    # Content of a post
    content = models.CharField(max_length=10000)
    # Date of post creation
    creation_datetime = models.DateTimeField()
    # Likes of a post
    likes = models.IntegerField()

    def __str__(self):
        return f"Post made by {self.poster.username} has {self.likes} likes"