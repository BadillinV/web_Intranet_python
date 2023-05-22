from datetime import datetime
from django.db import models
from auditlog.registry import auditlog

from company.models import User


class Room(models.Model):
    slug = models.SlugField()
    name = models.CharField(max_length=50, unique=True, verbose_name='Sala')
    location = models.CharField(max_length=50, verbose_name='Ubicación')
    color = models.CharField(max_length=20, verbose_name='Color')
    created_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name


class Reservation(models.Model):
    slug = models.SlugField()
    date_init = models.DateTimeField(default=datetime.now, verbose_name='Inicio reserva')
    date_end = models.DateTimeField(verbose_name='Fin reserva')
    reason = models.TextField(verbose_name='Motivo de la reserva')
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='reservations_u', verbose_name='Usuario')
    room = models.ForeignKey(Room, on_delete=models.CASCADE, related_name='reservations_r', verbose_name='Sala')
    created_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f'{self.date_init.astimezone().strftime("%d-%m-%Y %H:%M")} a {self.date_end.astimezone().strftime("%d-%m-%Y %H:%M")}'


auditlog.register(Room, exclude_fields=['id', 'slug', 'created_at'])
auditlog.register(Reservation, exclude_fields=['id', 'slug', 'created_at'])
