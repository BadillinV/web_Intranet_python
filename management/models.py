from django.db import models
from django.core.exceptions import ValidationError
from auditlog.registry import auditlog

from .validators import VideoExtensionValidator, DocumentExtensionValidator


# Create your models here.
class Area(models.Model):
    from company.models import Company

    slug = models.SlugField()
    name = models.CharField(max_length=65, verbose_name='Nombre del área', unique=False)
    bg = models.ImageField(upload_to='images/bg/', max_length=100, null=True, blank=True,
                           verbose_name='Fondo')
    icon = models.CharField(max_length=100, unique=False)
    company = models.ForeignKey(Company, on_delete=models.CASCADE, related_name='areas', verbose_name='Empresa')
    created_at = models.DateTimeField(auto_now=True)

    def clean(self):
        if self.bg:
            if Area.objects.exclude(pk=self.pk).filter(bg=self.bg).exists():
                raise ValidationError(
                    'La imagen de fondo ya esta asignado en otro registro. Puede intentar volver a cargar la imagen')

    def __str__(self):
        company = self.company
        return f'{self.name} -> ({company})'


class Gazette(models.Model):
    from company.models import Company

    slug = models.SlugField()
    name = models.CharField(max_length=50, verbose_name='Titulo Descriptivo', unique=True)
    uri_file = models.FileField(upload_to='gazette/', max_length=100, verbose_name='Documento Gaceta')
    company = models.ForeignKey(Company, on_delete=models.CASCADE, related_name='gazettes', verbose_name='Empresa')
    created_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f'{self.name} - {self.company.name}'


class Section(models.Model):
    slug = models.SlugField()
    name = models.CharField(max_length=90, verbose_name='Nombre Sección')
    bg = models.ImageField(upload_to='images/bg', max_length=100, null=True, blank=True, verbose_name='Fondo')
    area = models.ForeignKey(Area, on_delete=models.CASCADE, related_name='sections', verbose_name='Área')
    created_at = models.DateTimeField(auto_now=True)

    def clean(self):
        if self.bg:
            if Section.objects.exclude(pk=self.pk).filter(bg=self.bg).exists():
                raise ValidationError(
                    'La imagen de fondo ya esta asignado en otro registro. Puede intentar volver a cargar la imagen')

    def __str__(self):
        return f'{self.name} -> {self.area}'


class Gallery(models.Model):
    slug = models.SlugField()
    name = models.CharField(max_length=50, verbose_name='Nombre identificativo')
    uri_img = models.ImageField(upload_to='images/gallery', max_length=100, unique=True, verbose_name='Imagen')
    area = models.ForeignKey(Area, on_delete=models.CASCADE, related_name='gallery', verbose_name='Área')
    created_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f'{self.name} -> {self.area.name}'


class Video(models.Model):
    slug = models.SlugField()
    name = models.CharField(max_length=50, verbose_name='Nombre Identificativo')
    uri_video = models.FileField(upload_to='videos/', max_length=100, validators=[VideoExtensionValidator],
                                 unique=True, verbose_name='Video')
    description = models.TextField(null=True, blank=True, verbose_name='Descripción')
    area = models.ForeignKey(Area, on_delete=models.CASCADE, related_name='videos', verbose_name='Área')
    created_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f'{self.name} -> {self.area.name}'


class Entry(models.Model):
    slug = models.SlugField()
    name = models.CharField(max_length=50, verbose_name='Nombre del Grupo')
    description = models.TextField(verbose_name='Descripción')
    section = models.ForeignKey(Section, on_delete=models.CASCADE, related_name='entries', verbose_name='Sección')
    created_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f'{self.name} -> {self.section}'


class File(models.Model):
    slug = models.SlugField()
    name = models.CharField(max_length=50, verbose_name='Nombre archivo')
    uri_file = models.FileField(upload_to='documents/', max_length=100, validators=[DocumentExtensionValidator],
                                unique=True, verbose_name='Archivo')
    description = models.TextField(verbose_name='Descripción')
    protected = models.BooleanField(default=False, verbose_name='Archivo Protegido')
    entry = models.ForeignKey(Entry, on_delete=models.CASCADE, related_name='files', verbose_name='Grupo')
    created_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f'{self.name} -> {self.entry.name}'


auditlog.register(Area, exclude_fields=['id', 'slug', 'created_at'])
auditlog.register(Gazette, exclude_fields=['id', 'slug', 'created_at'])
auditlog.register(Section, exclude_fields=['id', 'slug', 'created_at'])
auditlog.register(Gallery, exclude_fields=['id', 'slug', 'created_at'])
auditlog.register(Video, exclude_fields=['id', 'slug', 'created_at'])
auditlog.register(Entry, exclude_fields=['id', 'slug', 'created_at'])
auditlog.register(File, exclude_fields=['id', 'slug', 'created_at'])
