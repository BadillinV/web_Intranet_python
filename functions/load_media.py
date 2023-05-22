import os
from io import BytesIO
from django.core.files.uploadedfile import InMemoryUploadedFile
from django.core.files.base import ContentFile


def load_image(path: str) -> InMemoryUploadedFile:
    with open(path, 'rb') as archivo_imagen:
        image_content = archivo_imagen.read()
        image_file = BytesIO(image_content)
        image_filename = os.path.basename(path)

    in_memory_file = InMemoryUploadedFile(
        ContentFile(image_file.read()),
        None,
        image_filename,
        'image/jpeg',
        len(image_content),
        None
    )

    return in_memory_file
