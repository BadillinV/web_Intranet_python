import os
import uuid
from datetime import datetime
from django.utils.text import slugify


def generate_new_name(instance, filename):
    default_range = 20
    date = datetime.now().strftime('%d-%m-%Y_%H-%M-%S')
    name_file, extension = os.path.splitext(filename)
    new_name = f'{slugify(instance.name).replace(" ", "_")}__{str(uuid.uuid4())[:default_range]}__{date}{extension}'

    while len(new_name) > 70:
        default_range -= 1
        new_name = f'{slugify(instance.name)}__{str(uuid.uuid4())[:default_range]}__{date}{extension}'

    return new_name
