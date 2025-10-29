from django.db import models

class Venue(models.Model):
    name = models.CharField(max_length=180)
    address = models.CharField(max_length=255)
    city = models.CharField(max_length=120, blank=True)
    capacity = models.PositiveIntegerField(default=0)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name
