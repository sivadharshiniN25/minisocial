from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.contrib.auth.models import User

from .models import Post, Comment, Like, Follow, Profile, Notification

@login_required
def home(request):

    posts = Post.objects.all().order_by("-created")

    users = User.objects.exclude(id=request.user.id)

    suggestions = []

    for user in users[:6]:
        is_following = Follow.objects.filter(
            follower=request.user,
            following=user
        ).exists()

        suggestions.append({
            "user": user,
            "is_following": is_following
        })

    notifications = Notification.objects.filter(user=request.user).order_by("-created")[:5]

    return render(request, "home.html", {
        "posts": posts,
        "suggestions": suggestions,
        "notifications": notifications
    })


@login_required
def like_post(request, post_id):

    post = Post.objects.get(id=post_id)

    like, created = Like.objects.get_or_create(user=request.user, post=post)

    if not created:
        like.delete()

    count = Like.objects.filter(post=post).count()

    return JsonResponse({"likes": count})


@login_required
def comment_post(request, post_id):

    text = request.POST.get("text")

    post = Post.objects.get(id=post_id)

    Comment.objects.create(

        user=request.user,
        post=post,
        text=text
    )

    if post.user != request.user:

        Notification.objects.create(

            user=post.user,
            message=f"{request.user.username} commented on your post"
        )

    return redirect("home")


@login_required
def follow_user(request, user_id):

    user = User.objects.get(id=user_id)

    follow, created = Follow.objects.get_or_create(

        follower=request.user,
        following=user
    )

    if not created:
        follow.delete()

    else:
        Notification.objects.create(

            user=user,
            message=f"{request.user.username} started following you"
        )

    return redirect("home")


@login_required
def profile(request, username):

    user = User.objects.get(username=username)

    posts = Post.objects.filter(user=user)

    followers = Follow.objects.filter(following=user).count()

    following = Follow.objects.filter(follower=user).count()

    return render(request, "profile.html", {

        "profile_user": user,
        "posts": posts,
        "followers": followers,
        "following": following
    })