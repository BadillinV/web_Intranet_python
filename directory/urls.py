from django.urls import path

from . import views

app_name: str = 'directory'

urlpatterns: list[path] = [
    path('create', views.DirectoryCreate.as_view(), name='directory-create'),
    path('contacts', views.DirectoryList.as_view(), name='directory-index'),
    path('<slug:slug>/detail', views.DirectoryDetail.as_view(), name='directory-detail'),
    path('<slug:slug>/update', views.DirectoryUpdate.as_view(), name='directory-update'),
    path('<slug:slug>/delete', views.DirectoryDelete.as_view(), name='directory-delete'),
    path('bulk/load', views.BulkLoad.as_view(), name='directory-bulk')
]
