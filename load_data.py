import functions.load_django
from functions.load_media import load_image
from django.contrib.contenttypes.models import ContentType
from django.contrib.auth.models import Group, Permission

from company.models import User, Company
from management.models import Video, Gallery, Section, Entry, File, Area, Gazette
from reservation.models import Room, Reservation
from directory.models import Directory

user: User = User.objects.create_superuser('soporte06', password='password')

# Creando Grupo Para usuarios comunes

comun = Group.objects.create(name='Simple')

view_entry = Permission.objects.get(codename='view_entry')
view_section = Permission.objects.get(codename='view_section')
view_gazette = Permission.objects.get(codename='view_gazette')
view_field = Permission.objects.get(codename='view_file')
view_reservation = Permission.objects.get(codename='view_reservation')
view_directory = Permission.objects.get(codename='view_directory')
view_gallery = Permission.objects.get(codename='view_gallery')
view_video = Permission.objects.get(codename='view_video')

comun.permissions.add(view_entry, view_section, view_gazette, view_field, view_reservation, view_directory,
                      view_gallery, view_video)

# Creando Grupo Administrador de Modulo

admin_module = Group.objects.create(name='Administrador Modulo')

content_types = ContentType.objects.get_for_models(Video, Gallery, Section, Entry, File)

for content_type in content_types.values():
    permissions = Permission.objects.filter(content_type=content_type)
    admin_module.permissions.add(*permissions)

# Creando administrador de Areas

admin_area = Group.objects.create(name='Administrador Áreas')

content_type = ContentType.objects.get_for_model(Area)
permissions = Permission.objects.filter(content_type=content_type)
admin_area.permissions.add(*permissions)

# Creando administrador de Usuarios

admin_user = Group.objects.create(name='Administrador de Usuarios')

content_type = ContentType.objects.get_for_model(User)
permissions = Permission.objects.filter(content_type=content_type)
admin_user.permissions.add(*permissions)

# Creando administrador de la Gaceta

admin_gazette = Group.objects.create(name='Administrar Gaceta')

content_type = ContentType.objects.get_for_model(Gazette)
permissions = Permission.objects.filter(content_type=content_type)
admin_gazette.permissions.add(*permissions)

# Creando administrador de reservas

admin_reservation = Group.objects.create(name='Administrador Reservas')

content_types = ContentType.objects.get_for_models(Room, Reservation)

for content_type in content_types.values():
    permissions = Permission.objects.filter(content_type=content_type)
    admin_reservation.permissions.add(*permissions)

# Creando Reservista

reservist = Group.objects.create(name='Reservar Sala')

content_type = ContentType.objects.get_for_model(Reservation)
permissions = Permission.objects.filter(content_type=content_type)
reservist.permissions.add(*permissions)

# Creando administrador de director

admin_directory = Group.objects.create(name='Administrador Directorio')

content_type = ContentType.objects.get_for_model(Directory)
permissions = Permission.objects.filter(content_type=content_type)
admin_directory.permissions.add(*permissions)

# Creando administrador de companias

admin_company = Group.objects.create(name='Administrador Empresas')

content_type = ContentType.objects.get_for_model(Company)
permissions = Permission.objects.filter(content_type=content_type)
admin_company.permissions.add(*permissions)
