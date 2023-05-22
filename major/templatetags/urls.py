from django import template
from urllib.parse import urljoin
from django.urls import reverse
from django.conf import settings

register = template.Library()


@register.simple_tag(takes_context=True)
def active_page(context, page_reference) -> str:
    path = context['request'].path
    page_url = reverse(page_reference)

    if page_url == path:
        return 'active'

    return ''


@register.simple_tag(takes_context=True)
def active_page_slug(context, page_reference, slug) -> str:
    path = context['request'].path
    page_url = reverse(page_reference, args=[slug])

    if page_url == path:
        return 'active'

    return ''


@register.filter
def absolute_url(relative_url: str):
    if relative_url.startswith('http'):
        return relative_url
    base_url = settings.BASE_URL
    return urljoin(base_url, relative_url)
