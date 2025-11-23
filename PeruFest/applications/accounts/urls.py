from django.urls import path
from django.contrib.auth import views as auth_views
from django.urls import reverse_lazy
from . import views

app_name = "accounts"

urlpatterns = [
    path(
        "login/",
        auth_views.LoginView.as_view(
            template_name="accounts/login.html",
            redirect_authenticated_user=True,
            next_page=reverse_lazy("events:home"),
        ),
        name="login",
    ),
    path(
        "logout/",
        auth_views.LogoutView.as_view(next_page=reverse_lazy("events:home")),
        name="logout",
    ),
    path("register/", views.register, name="register"),
    path("artists/", views.artist_list, name="artist_list"),
    path("artists/<int:pk>/", views.artist_detail, name="artist_detail"),
    path("become-artist/", views.become_artist, name="become_artist"),
    path("artists/", views.artist_list, name="artist_list"),
    path("artists/<int:pk>/", views.artist_detail, name="artist_detail"),
]
