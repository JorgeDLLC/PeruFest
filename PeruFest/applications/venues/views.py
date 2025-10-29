from django.views.generic import ListView
from .models import Venue

class VenueListView(ListView):
    template_name = "venues/list.html"
    model = Venue
