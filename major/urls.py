from django.urls import path
from . import views

app_name: str = 'major'

urlpatterns: list[path] = [
    path('', views.index, name='index'),
    path('403/permission_denied', views.error_403, name='403'),
    path('404/page_not_fount', views.error_404, name='404'),
]
