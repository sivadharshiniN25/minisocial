from django.db import models
from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver


DEFAULT_PROFILE = "https://i.pinimg.com/474x/65/1c/6d/651c6da502353948bdc929f02da2b8e0.jpg?nii=t"


class Profile(models.Model):

    user = models.OneToOneField(User, on_delete=models.CASCADE)

    bio = models.TextField(blank=True)

    profile_pic = models.URLField(default=DEFAULT_PROFILE)

    def __str__(self):
        return self.user.username


class Post(models.Model):

    user = models.ForeignKey(User, on_delete=models.CASCADE)

    content = models.TextField()

    created = models.DateTimeField(auto_now_add=True)


class Comment(models.Model):

    user = models.ForeignKey(User, on_delete=models.CASCADE)

    post = models.ForeignKey(Post, on_delete=models.CASCADE)

    text = models.TextField()

    created = models.DateTimeField(auto_now_add=True)


class Like(models.Model):

    user = models.ForeignKey(User, on_delete=models.CASCADE)

    post = models.ForeignKey(Post, on_delete=models.CASCADE)


class Follow(models.Model):

    follower = models.ForeignKey(User, related_name="following", on_delete=models.CASCADE)

    following = models.ForeignKey(User, related_name="followers", on_delete=models.CASCADE)


class Notification(models.Model):

    user = models.ForeignKey(User, on_delete=models.CASCADE)

    message = models.TextField()

    created = models.DateTimeField(auto_now_add=True)

    is_read = models.BooleanField(default=False)
@receiver(post_save, sender=User)
def create_profile(sender, instance, created, **kwargs):

    if created:
        Profile.objects.create(user=instance)