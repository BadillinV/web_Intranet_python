from django.shortcuts import render
from django.http import HttpRequest

from management.models import Area


# Create your views here.
def index(request: HttpRequest) -> render:
    return render(request, 'major/index.html')


def error_403(request: HttpRequest) -> render:
    return render(request, '403.html', {'back': request.META.get('HTTP_REFERER')})


def error_404(request: HttpRequest) -> render:
    return render(request, '404.html')
