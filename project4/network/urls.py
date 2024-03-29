
from django.urls import path

from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("/<int:page_number>", views.index, name="index"),
    path("login", views.login_view, name="login"),
    path("logout", views.logout_view, name="logout"),
    path("register", views.register, name="register"),
    path("<int:user_id>", views.profile_page, name="profile_page"),
    path("<int:user_id>/<int:page_number>", views.profile_page, name="profile_page"),
    path("followed", views.followed, name="followed"),
    path("followed/<int:page_number>", views.followed, name="followed"),
    # Api routes
    # Route for rendering new page in pagination
    # path("network/render_page/<int:page_number>", views.render_page, name="render_page"),
    # route for checking if logged in user follows a user with id of user_id
    path("network/get_user_info/<int:user_id>", views.get_user_info, name="get_user_info"),
    # route for updating post_content
    path("network/edit_post/<int:post_id>", views.edit_post, name="edit_post"),
    # action is either follow or unfollow
    path("network/<str:follow_action>/<int:user_id>", views.follow, name="follow"),
    # router for geting like info
    path("network/like_info/<str:post_id>", views.get_like_info, name="get_like_info"),
    # route for liking and unliking
    path("network/like/<str:action>/<str:post_id>", views.like, name="like")
]
