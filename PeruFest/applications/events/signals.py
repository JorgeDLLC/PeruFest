from django.db.models.signals import post_save, pre_delete
from django.dispatch import receiver
from .models import Participation

@receiver(post_save, sender=Participation)
def update_count_on_save(sender, instance, created, **kwargs):
    artist = instance.artist

    # Recalcular siempre (más seguro que sumar/restar a mano)
    confirmed = Participation.objects.filter(
        artist=artist,
        status=Participation.CONFIRMED
    ).count()

    artist.participation_count = confirmed
    artist.save(update_fields=["participation_count"])


@receiver(pre_delete, sender=Participation)
def update_count_on_delete(sender, instance, **kwargs):
    artist = instance.artist
    confirmed = Participation.objects.filter(
        artist=artist,
        status=Participation.CONFIRMED
    ).exclude(pk=instance.pk).count()

    artist.participation_count = confirmed
    artist.save(update_fields=["participation_count"])
