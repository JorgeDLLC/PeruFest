from django.urls import path
from .views import HomeView, EventListView
app_name = "events"
urlpatterns = [
    path("", HomeView.as_view(), name="home"),
    path("list/", EventListView.as_view(), name="list"),
]
