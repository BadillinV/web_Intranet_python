import uuid
from django.dispatch import receiver
from django.db.models.signals import pre_save

from .models import Area, Section, Gallery, Video, Entry, File, Gazette
from functions.utils import generate_new_name


@receiver(pre_save, sender=Gazette)
@receiver(pre_save, sender=File)
@receiver(pre_save, sender=Entry)
@receiver(pre_save, sender=Video)
@receiver(pre_save, sender=Gallery)
@receiver(pre_save, sender=Section)
@receiver(pre_save, sender=Area)
def generate_slug(sender, instance, **kwargs):
    if not instance.slug:
        instance.slug = str(uuid.uuid4())[:50]


@receiver(pre_save, sender=Section)
@receiver(pre_save, sender=Area)
def change_bg_name(sender, instance, **kwargs):
    if not instance.pk:
        if instance.bg:
            instance.bg.name = generate_new_name(instance, instance.bg.name)
    else:
        current_instance = sender.objects.get(pk=instance.pk)
        if instance.bg != current_instance.bg:
            instance.bg.name = generate_new_name(instance, instance.bg.name)


@receiver(pre_save, sender=Gallery)
def change_gallery_image_name(sender, instance, **kwargs):
    if not instance.pk:
        if instance.uri_img:
            instance.uri_img.name = generate_new_name(instance, instance.uri_img.name)
    else:
        current_instance = sender.objects.get(pk=instance.pk)
        if instance.uri_img != current_instance.uri_img:
            instance.uri_img.name = generate_new_name(instance, instance.uri_img.name)


@receiver(pre_save, sender=Video)
def change_video_name(sender, instance, **kwargs):
    if not instance.pk:
        if instance.uri_video:
            instance.uri_video.name = generate_new_name(instance, instance.uri_video.name)
    else:
        current_instance = sender.objects.get(pk=instance.pk)
        if instance.uri_video != current_instance.uri_video:
            instance.uri_video.name = generate_new_name(instance, instance.uri_video.name)


@receiver(pre_save, sender=Gazette)
@receiver(pre_save, sender=File)
def change_files_name(sender, instance, **kwargs):
    if not instance.pk:
        if instance.uri_file:
            instance.uri_file.name = generate_new_name(instance, instance.uri_file.name)
    else:
        current_instance = sender.objects.get(pk=instance.pk)
        if instance.uri_file != current_instance.uri_file:
            instance.uri_file.name = generate_new_name(instance, instance.uri_file.name)
