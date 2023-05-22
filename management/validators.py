from django.core.exceptions import ValidationError
from django.utils.deconstruct import deconstructible


@deconstructible
class VideoExtensionValidator:

    def __init__(self, extensions=('mp4', 'webm', 'ogg')):
        self.extensions = extensions

    def __call__(self, value):
        ext = value.name.split('.')[-1].lower()
        if ext not in self.extensions:
            raise ValidationError(f'El archivo debe ser una extensión de video {", ".join(self.extensions)}')


class DocumentExtensionValidator:

    def __init__(self, extensions=('docx', 'xlsx', 'pptx', 'cvs', 'xls', 'doc', 'jpg', 'png', 'pdf')):
        self.extensions = extensions

    def __call__(self, value):
        ext = value.name.split('.')[-1].lower()
        if ext not in self.extensions:
            raise ValidationError(f'El archivo debe ser una extensión valida {", ".join(self.extensions)}')
