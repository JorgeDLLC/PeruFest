from django.db.models.signals import post_save
from django.dispatch import receiver
from django.conf import settings
from .models import ArtistProfile

@receiver(post_save, sender=settings.AUTH_USER_MODEL)
def create_artist_profile(sender, instance, created, **kwargs):
    # solo si tú tienes un flag en User, ej: instance.is_artist
    if created and getattr(instance, "is_artist", False):
        ArtistProfile.objects.create(
            user=instance,
            display_name=instance.get_full_name() or instance.username
        )
