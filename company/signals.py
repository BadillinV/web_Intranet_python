import uuid
from django.db.models.signals import pre_save
from django.dispatch import receiver
from django.utils.text import slugify

from .models import Company, User
from functions.utils import generate_new_name


# Señales
@receiver(pre_save, sender=Company)
def change_image_name(sender, instance, **kwargs):
    if not instance.pk:
        instance.uri_logo.name = generate_new_name(instance, instance.uri_logo.name)
    else:
        current_instance = sender.objects.get(pk=instance.pk)
        if instance.uri_logo != current_instance.uri_logo:
            instance.uri_logo.name = generate_new_name(instance, instance.uri_logo.name)


@receiver(pre_save, sender=Company)
def generate_company_slug(sender, instance, **kwargs):
    if not instance.slug:
        instance.slug = str(uuid.uuid4())[:50]


@receiver(pre_save, sender=User)
def generate_user_slug(sender, instance, **kwargs):
    default_range = 40
    if not instance.slug:
        instance.slug = f'{slugify(instance.username)}_{str(uuid.uuid4())[:default_range]}'

        while len(instance.slug) > 50:
            default_range -= 1
            instance.slug = f'{slugify(instance.username)}_{str(uuid.uuid4())[:default_range]}'
