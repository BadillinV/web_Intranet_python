from django.db import models

from auditlog.registry import auditlog


class Directory(models.Model):
    slug = models.SlugField()
    full_name = models.CharField(max_length=100, verbose_name='Nombre Completo')
    position = models.CharField(max_length=70, verbose_name='Puesto')
    email = models.EmailField(max_length=70, null=True, blank=True, verbose_name='Email')
    phone = models.CharField(max_length=30, null=True, blank=True, verbose_name='Teléfono')
    mobile = models.CharField(max_length=30, null=True, blank=True, verbose_name='Celular')
    ext = models.CharField(max_length=15, null=True, blank=True, verbose_name='Extensión')
    location = models.CharField(max_length=30, verbose_name='Localización')
    company = models.CharField(max_length=30, verbose_name='Empresa')
    departament = models.CharField(max_length=50, verbose_name='Área o Departamento')
    created_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f'{self.full_name} - {self.email}'


auditlog.register(Directory, exclude_fields=['id', 'slug', 'created_at'])
