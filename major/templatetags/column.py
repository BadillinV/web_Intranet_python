from django import template
from django.db import models
from django.utils.safestring import mark_safe

register = template.Library()


@register.simple_tag()
def label(instance: models.Model, column: str) -> str:
    html: str = f'''
    <div class="detail">
        <label>{instance._meta.get_field(column).verbose_name.title()}:</label>
    '''

    content = getattr(instance, column)

    if not isinstance(content, models.Manager):
        html += f'''
            <p>{content}</p>
        </div>
        '''
    else:
        html += '<ol>'
        for item in content.all():
            html += f'''
                    <li>{item}</li>
                '''
        html += '''
            </ol>
        </div>
        '''

    return mark_safe(html)
