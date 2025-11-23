from django.urls import path
from .views import HomeView, EventListView, EventDetailView
app_name = "events"
urlpatterns = [
    path("", EventListView.as_view(), name="home"),
    path("<int:pk>/", EventDetailView.as_view(), name="detail"),
]
