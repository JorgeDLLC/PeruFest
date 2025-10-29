from django.shortcuts import render
from django.views.generic import ListView, TemplateView
from .models import Event

class HomeView(TemplateView):
    template_name = "events/home.html"

class EventListView(ListView):
    template_name = "events/list.html"
    model = Event
    queryset = Event.objects.filter(published=True).order_by("start_date")
