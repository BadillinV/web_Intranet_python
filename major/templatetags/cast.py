import re

from django import template

register = template.Library()


@register.filter()
def boolean(value) -> str:
    if value:
        return 'Verdadero'

    return 'Falso'


@register.simple_tag(takes_context=True)
def assign_title(context, area):
    request = context['request']

    if request.user.areas.all() or request.user.is_superuser:
        company_initials = re.sub('(?<=\w)\w', '', area.company.name.upper()).replace(" ", "")
        return f'{area.name} - ({company_initials})'
    else:
        return area.name
