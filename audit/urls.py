from django.urls import path

from . import views

app_name: str = 'audit'

urlpatterns: [path] = [
    path('log/entries', views.history, name='audit-index')
]
