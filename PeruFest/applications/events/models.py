from django.db import models
from django.conf import settings
from venues.models import Venue

class Event(models.Model):
    organizer = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="organized_events")
    title = models.CharField(max_length=200)
    summary = models.TextField()
    venue = models.ForeignKey(Venue, on_delete=models.PROTECT)
    start_date = models.DateField()
    end_date = models.DateField()
    published = models.BooleanField(default=False)

    def __str__(self):
        return self.title

class Session(models.Model):
    event = models.ForeignKey(Event, on_delete=models.CASCADE, related_name="sessions")
    starts_at = models.DateTimeField()
    ends_at = models.DateTimeField()
