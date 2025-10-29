from django.urls import path
from .views import VenueListView
app_name = "venues"
urlpatterns = [ path("", VenueListView.as_view(), name="list") ]
