from django.http import HttpRequest
from django.db.models import Q

from management.models import Area


def options_menu(request: HttpRequest) -> dict:
    if request.user.is_authenticated:
        company_user = request.user.company
        admin_areas = request.user.areas.all()
        if company_user:
            if admin_areas:
                areas_menu = Area.objects.filter(Q(company=company_user) | Q(pk__in=admin_areas)).order_by('name')
            else:
                areas_menu = Area.objects.filter(company=company_user).order_by('name')
        else:
            areas_menu = Area.objects.all().order_by('name')
    else:
        areas_menu = None

    return {'areas_menu': areas_menu}
