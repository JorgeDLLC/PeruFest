from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    class Roles(models.TextChoices):
        ORGANIZER = "ORGANIZER", "Organizador"
        ARTIST = "ARTIST", "Artista"
        ATTENDEE = "ATTENDEE", "Asistente"

    role = models.CharField(max_length=20, choices=Roles.choices, default=Roles.ATTENDEE)
    phone = models.CharField(max_length=20, blank=True)
