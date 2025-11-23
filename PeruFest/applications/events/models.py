from django.db import models
from django.conf import settings

class Event(models.Model):
    organizer = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="organized_events")
    title = models.CharField(max_length=200)
    summary = models.TextField()
    venue = models.ForeignKey("venues.Venue", on_delete=models.PROTECT)  
    start_date = models.DateField()
    end_date = models.DateField()
    published = models.BooleanField(default=False)
    poster = models.ImageField(upload_to="events/posters/",blank=True,null=True)
    artists = models.ManyToManyField(
        "accounts.ArtistProfile",
        through="Participation",
        related_name="events"
    )
    def __str__(self):
        return self.title

class Session(models.Model):
    event = models.ForeignKey("events.Event", on_delete=models.CASCADE, related_name="sessions")  
    starts_at = models.DateTimeField()
    ends_at = models.DateTimeField()

class EventImage(models.Model):
    event = models.ForeignKey(Event, on_delete=models.CASCADE, related_name="images")
    image = models.ImageField(upload_to="events/gallery/")
    caption = models.CharField(max_length=140, blank=True)

    def __str__(self):
        return f"Imagen de {self.event.title}"
    
class Participation(models.Model):
    INVITED = "invited"
    CONFIRMED = "confirmed"
    REJECTED = "rejected"

    STATUS_CHOICES = [
        (INVITED, "Invitado"),
        (CONFIRMED, "Confirmado"),
        (REJECTED, "Rechazado"),
    ]

    event = models.ForeignKey(Event, on_delete=models.CASCADE)
    artist = models.ForeignKey("accounts.ArtistProfile", on_delete=models.CASCADE)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default=INVITED)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ("event", "artist")  # evita duplicados

    def __str__(self):
        return f"{self.artist.display_name} @ {self.event.title}"