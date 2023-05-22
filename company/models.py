from django.db import models
from django.contrib.auth.models import AbstractUser

from auditlog.registry import auditlog


# Create your models here.
class Company(models.Model):
    slug = models.SlugField()
    name = models.CharField(max_length=50, unique=True, verbose_name='Razón Social')
    uri_logo = models.ImageField(upload_to='images/', max_length=100, unique=True, verbose_name='Logotipo')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class User(AbstractUser):
    from management.models import Area

    slug = models.SlugField()
    areas = models.ManyToManyField(Area, blank=True, related_name='users', verbose_name='Administrar Areas')
    company = models.ForeignKey(Company, on_delete=models.CASCADE, null=True, blank=True, related_name='users',
                                verbose_name='Em              presa')


auditlog.register(Company, exclude_fields=['id', 'slug', 'created_at'])
auditlog.register(User, exclude_fields=['id', 'slug', 'created_at'])
