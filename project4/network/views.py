from django.contrib.auth import authenticate, login, logout
from django.db import IntegrityError
from django.http import HttpResponse, HttpResponseRedirect
from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.urls import reverse
from django.http import JsonResponse
import json
from .util import *
import datetime
from django.shortcuts import get_object_or_404
from .models import User, Post


def index(request, page_number=None):
    if request.method == "POST":
        post_content = request.POST["post_content"]
        new_post = Post(poster=request.user, content=post_content, creation_datetime=datetime.datetime.now(), likes=0)
        new_post.save()
    posts = Post.objects.all().order_by("creation_datetime").reverse()
    num_posts = range(num_page(posts))
    # If page nuber wasn't given out assign it to 0
    if not page_number:
        page_number = 0
    posts = assign_posts(posts, page_number)
    return render(request, "network/index.html", {
        "posts": posts,
        "page_number": page_number,
        "next": page_number+1,
        "previous": page_number-1,
        "num_posts": num_posts
    })


def login_view(request):
    if request.method == "POST":

        # Attempt to sign user in
        username = request.POST["username"]
        password = request.POST["password"]
        user = authenticate(request, username=username, password=password)

        # Check if authentication successful
        if user is not None:
            login(request, user)
            return HttpResponseRedirect(reverse("index"))
        else:
            return render(request, "network/login.html", {
                "message": "Invalid username and/or password."
            })
    else:
        return render(request, "network/login.html")


def logout_view(request):
    logout(request)
    return HttpResponseRedirect(reverse("index"))


def register(request):
    if request.method == "POST":
        username = request.POST["username"]
        email = request.POST["email"]

        # Ensure password matches confirmation
        password = request.POST["password"]
        confirmation = request.POST["confirmation"]
        if password != confirmation:
            return render(request, "network/register.html", {
                "message": "Passwords must match."
            })

        # Attempt to create new user
        try:
            user = User.objects.create_user(username, email, password, follows=0, following=0, followed_users="")
            user.save()
        except IntegrityError:
            return render(request, "network/register.html", {
                "message": "Username already taken."
            })
        login(request, user)
        return HttpResponseRedirect(reverse("index"))
    else:
        return render(request, "network/register.html")


def profile_page(request, user_id, page_number=None):
    user = get_object_or_404(User, id=user_id)
    posts = Post.objects.filter(poster=user).order_by("creation_datetime").reverse()
    num_posts = range(num_page(posts))
    # If page nuber wasn't given out assign it to 0
    if not page_number:
        page_number = 0
    posts = assign_posts(posts, page_number)
    return render(request, "network/profile_page.html", {
        "user": user,
        "posts": posts,
        "page_number": page_number,
        "next": page_number + 1,
        "previous": page_number - 1,
        "num_posts": num_posts
    })
@login_required
def followed(request, page_number=None):
    posts = []
    followed_users = request.user.followed_users.split(",")
    followed_users.pop()
    for username in followed_users:
        user = User.objects.get(username=username)
        for post in Post.objects.filter(poster=user):
            posts.append(post)
    num_posts = range(num_page(posts))
    # If page nuber wasn't given out assign it to 0
    if not page_number:
        page_number = 0
    posts = assign_posts(posts, page_number)
    return render(request, "network/followed.html", {
        "posts": posts,
        "page_number": page_number,
        "next": page_number + 1,
        "previous": page_number - 1,
        "num_posts": num_posts
    })

@login_required
def follow(request, follow_action, user_id):
    if request.method == "POST":
        user = User.objects.get(id=user_id)
        logged_in_user = User.objects.get(id=request.user.id)
        # If action is follow add user to logged_in followed_users and increment user following and logged in user follows
        if follow_action == "Follow":
            user.following += 1
            logged_in_user.followed_users += f"{user.username},"
            logged_in_user.follows += 1
        # Do exactly the same thing but decrement and remove from followed_users
        else:
            # If logged_in user unfollows given user remove him from followers list
            user.following -= 1
            followed_users = logged_in_user.followed_users.split(",")
            followed_users.remove(user.username)
            logged_in_user.followed_users = ",".join(followed_users) if followed_users else ""
            logged_in_user.follows -= 1
        # Save made changes
        logged_in_user.save()
        user.save()
    return HttpResponse(status=204)
def get_user_info(request, user_id):
    user = User.objects.get(id=user_id)
    # Messeage is yes if given user is in followed_users of logged in user
    response = {"followers": user.following, "follows": user.follows, "message": "no"}
    if request.user.is_authenticated:
        if User.objects.get(id=user_id).username in request.user.followed_users.split(","):
            response["message"] = "yes"
    return JsonResponse(response, status=201)
@login_required
def edit_post(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    # If user who is currently logged in is not the original poster of the post do not allow to edit post
    if request.user.id != post.poster.id:
        return JsonResponse({"message": "Action forbidden"})
    # Load new_post content from the request
    data = json.loads(request.body)
    # Change post content to the new post content and save changes
    post.content = data["new_content"]
    post.save()
    return JsonResponse({"message": "success"})
@login_required
def like(request, action, post_id):
    post_id = post_id.replace("p", "")
    post = get_object_or_404(Post, id=post_id)
    if not request.user.likes:
        request.user.likes = ""
    if action == "like":
        post.likes += 1
        request.user.likes += f"{post_id},"
    else:
        post.likes -= 1
        new_likes = request.user.likes.split(",")
        new_likes.remove(post_id)
        request.user.likes = ",".join(new_likes) if new_likes else ""
    post.save()
    request.user.save()
    return JsonResponse({"message":"success"},status=201)

def get_like_info(request, post_id):
    post_id = post_id.replace("p", "")
    post = get_object_or_404(Post, id=post_id)
    response = {"likes":post.likes}
    if request.user.is_authenticated:
        if not request.user.likes:
            request.user.likes = ""
        if post_id in request.user.likes.split(","):
            response["action"] = "unlike"
        else:
            response["action"] = "like"
    return JsonResponse(response)


