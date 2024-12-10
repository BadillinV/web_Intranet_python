from django.urls import path
from django.contrib.auth.views import LogoutView

from . import views

app_name: str = 'company'

urlpatterns: list[path] = [
    path('company/create', views.CompanyCreate.as_view(), name='company-create'),
    path('company/companies', views.CompanyList.as_view(), name='company-index'),
    path('company/<slug:slug>/detail', views.CompanyDetail.as_view(), name='company-detail'),
    path('company/<slug:slug>/update', views.CompanyUpdate.as_view(), name='company-update'),
    path('company/<slug:slug>/delete', views.CompanyDelete.as_view(), name='company-delete'),
    path('access/login', views.Login.as_view(), name='login'),
    path('access/logout', LogoutView.as_view(next_page='company:login'), name='logout'),
    path('user/create', views.UserCreate.as_view(), name='user-create'),
    path('user/users', views.UserList.as_view(), name='user-index'),
    path('user/<slug:slug>/detail', views.UserDetail.as_view(), name='user-detail'),
    path('user/<slug:slug>/update', views.UserUpdate.as_view(), name='user-update'),
    path('user/<slug:slug>/password', views.UserChangePassword.as_view(), name='user-passwd'),
    path('user/<slug:slug>/delete', views.UserDelete.as_view(), name='user-delete'),
    path('company/filter', views.company_filter, name='company-filter'),
    path('user/filter', views.user_filter, name='user-filter')
]
