from django.shortcuts import render
from django.views.generic import ListView, TemplateView, DetailView
from .models import Event
from applications.accounts.models import ArtistProfile

class HomeView(TemplateView):
    template_name = "events/home.html"

class EventListView(ListView):
    template_name = "events/list.html"
    model = Event
    queryset = Event.objects.filter(published=True).order_by("start_date")
    context_object_name = "events"
    
    def get_queryset(self):
            qs = Event.objects.filter(published=True).order_by("start_date")
            q = self.request.GET.get("q")
            if q:
                qs = qs.filter(title__icontains=q)
            return qs

class EventDetailView(DetailView):
    template_name = "events/detail.html"
    model = Event
    context_object_name = "event"

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        event = self.object
        ctx["sessions"] = event.sessions.order_by("starts_at")
        ctx["ticket_types"] = event.ticket_types.filter(is_active=True)
        ctx["top_artists"] = ArtistProfile.objects.filter(is_public=True).order_by("-participation_count")[:5]
        return ctx