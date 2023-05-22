import uuid
from django.dispatch import receiver
from django.db.models.signals import pre_save

from .models import Directory


@receiver(pre_save, sender=Directory)
def generate_slug(sender, instance, **kwargs):
    if not instance.slug:
        instance.slug = str(uuid.uuid4())[:50]
