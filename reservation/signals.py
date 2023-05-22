import uuid
from django.dispatch import receiver
from django.db.models.signals import pre_save

from .models import Room, Reservation


@receiver(pre_save, sender=Reservation)
@receiver(pre_save, sender=Room)
def room_slug(sender, instance, **kwargs):
    if not instance.slug:
        instance.slug = str(uuid.uuid4())[:50]
