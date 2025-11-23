from django.contrib.auth.models import AbstractUser
from django.db import models
from django.conf import settings

class User(AbstractUser):
    class Roles(models.TextChoices):
        ORGANIZER = "ORGANIZER", "Organizador"
        ARTIST = "ARTIST", "Artista"
        ATTENDEE = "ATTENDEE", "Asistente"

    role = models.CharField(max_length=20, choices=Roles.choices, default=Roles.ATTENDEE)
    phone = models.CharField(max_length=20, blank=True)
    is_artist = models.BooleanField(default=False)
    
class ArtistProfile(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="artist_profile"
    )

    display_name = models.CharField(max_length=120)
    photo = models.ImageField(upload_to="artists/photos/", blank=True, null=True)
    bio = models.TextField(blank=True)

    instagram = models.URLField(blank=True)
    facebook = models.URLField(blank=True)
    tiktok = models.URLField(blank=True)
    youtube = models.URLField(blank=True)
    spotify = models.URLField(blank=True)
    website = models.URLField(blank=True)

    participation_count = models.PositiveIntegerField(default=0)  # ranking

    is_public = models.BooleanField(default=True)

    def __str__(self):
        return self.display_name
