
from django.urls import path

from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("login", views.login_view, name="login"),
    path("logout", views.logout_view, name="logout"),
    path("register", views.register, name="register"),
    path("<int:user_id>", views.profile_page, name="profile_page"),

    # Api routes
    # action is either follow or unfollow
    path("network/<str:action>/<int:user_id>")
]
