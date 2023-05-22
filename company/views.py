import os
from django.urls import reverse_lazy
from django.http import HttpRequest
from django.shortcuts import render
from django.views.generic import CreateView, ListView, DetailView, UpdateView, DeleteView, FormView
from django.contrib.auth.views import LoginView, LogoutView
from django.contrib.auth.forms import AdminPasswordChangeForm
from django.contrib.auth.mixins import PermissionRequiredMixin
from django.contrib.auth.decorators import permission_required
from django.contrib.auth.models import Group

from .models import Company, User
from management.models import Area
from .forms import UserForm, UserChange, LoginForm
from .filters import CompanyFilter, UserFilter
from major.mixin import MessageMixin


# Create your views here.
class CompanyCreate(MessageMixin, PermissionRequiredMixin, CreateView):
    permission_required = 'company.add_company'
    model = Company
    fields = ['name', 'uri_logo']
    template_name = 'company/create.html'
    success_url = reverse_lazy('company:company-index')
    success_message = '¡Empresa creada correctamente!'
    error_message = '¡Error al crear la empresa!, INTENTE NUEVAMENTE'


class CompanyList(PermissionRequiredMixin, ListView):
    permission_required = 'company.view_company'
    model = Company
    context_object_name = 'companies'
    ordering = '-created_at'
    template_name = 'company/index.html'
    paginate_by = 5


class CompanyDetail(PermissionRequiredMixin, DetailView):
    permission_required = 'company.view_company'
    model = Company
    context_object_name = 'company'
    template_name = 'company/detail.html'


class CompanyUpdate(MessageMixin, PermissionRequiredMixin, UpdateView):
    permission_required = 'company.change_company'
    model = Company
    fields = ['name', 'uri_logo']
    context_object_name = 'company'
    template_name = 'company/update.html'
    success_url = reverse_lazy('company:company-index')
    success_message = '¡Modificación Correcta!'
    error_message = '¡Error al modificar!, INTENTE NUEVAMENTE'

    def form_valid(self, form):
        # Obtener la nueva instancia del modelo
        instance: Company = form.save(commit=False)

        # Instancia actual del modelo
        old_instance: Company = self.get_object()

        if 'uri_logo' in self.request.FILES:
            if old_instance.uri_logo:
                os.remove(old_instance.uri_logo.path)

        return super().form_valid(form)


class CompanyDelete(MessageMixin, PermissionRequiredMixin, DeleteView):
    permission_required = 'company.delete_company'
    model = Company
    context_object_name = 'company'
    template_name = 'company/delete.html'
    success_url = reverse_lazy('company:company-index')
    success_message = '¡Eliminación completada!'
    error_message = '¡Error al eliminar!, INTENTE NUEVAMENTE'

    def form_valid(self, form):
        instance: Company = self.get_object()

        if instance.uri_logo:
            os.remove(instance.uri_logo.path)

        return super().form_valid(form)


class Login(MessageMixin, LoginView):
    redirect_authenticated_user = True
    template_name = 'user/login.html'
    form_class = LoginForm
    success_message = '¡Acceso Correcto!'
    error_message = '¡Error en las credenciales!'

    def get_success_url(self):
        return reverse_lazy('major:index')


class UserCreate(MessageMixin, PermissionRequiredMixin, CreateView):
    permission_required = 'company.add_user'
    model = User
    form_class = UserForm
    template_name = 'user/create.html'
    success_url = reverse_lazy('company:user-index')
    success_message = '¡Usuario creado correctamente!'
    error_message = "¡Error al crear el usuario!, INTENTE NUEVAMENTE"

    def get_form(self, form_class=None):
        form = super().get_form(form_class)

        areas = Area.objects.all().order_by('name')
        companies = Company.objects.all().order_by('name')
        groups = Group.objects.all().order_by('name')

        form.fields['areas'].queryset = areas
        form.fields['company'].queryset = companies
        form.fields['groups'].queryset = groups

        return form

    def form_valid(self, form):
        response = super().form_valid(form)
        groups = form.cleaned_data.get('groups')
        areas = form.cleaned_data.get('areas')
        permissions = form.cleaned_data.get('user_permissions')

        self.object.groups.add(*groups)
        self.object.areas.add(*areas)
        self.object.user_permissions.add(*permissions)

        return response


class UserList(PermissionRequiredMixin, ListView):
    permission_required = 'company.view_user'
    model = User
    ordering = '-pk'
    paginate_by = 5
    context_object_name = 'users'
    template_name = 'user/index.html'


class UserDetail(PermissionRequiredMixin, DetailView):
    permission_required = 'company.view_user'
    model = User
    context_object_name = 'user'
    template_name = 'user/detail.html'


class UserUpdate(MessageMixin, PermissionRequiredMixin, UpdateView):
    permission_required = 'company.change_user'
    model = User
    form_class = UserChange
    context_object_name = 'user'
    template_name = 'user/update.html'
    success_url = reverse_lazy('company:user-index')
    success_message = '¡Modificación Correcta!'
    error_message = '¡Error al modificar!, INTENTE NUEVAMENTE'

    def get_form(self, form_class=None):
        form = super().get_form(form_class)

        areas = Area.objects.all().order_by('name')
        companies = Company.objects.all().order_by('name')
        groups = Group.objects.all().order_by('name')

        form.fields['areas'].queryset = areas
        form.fields['company'].queryset = companies
        form.fields['groups'].queryset = groups
        form.fields['password'].help_text = None

        return form


class UserChangePassword(MessageMixin, PermissionRequiredMixin, FormView):
    permission_required = 'company.change_user'
    form_class = AdminPasswordChangeForm
    template_name = 'user/change.html'
    success_url = reverse_lazy('company:user-index')
    success_message = '¡Modificación Del Password, Correcta!'
    error_message = '¡Error al modificar el password!, INTENTE NUEVAMENTE'

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs['user'] = self.user
        return kwargs

    def dispatch(self, request, *args, **kwargs):
        self.user = User.objects.get(slug=kwargs['slug'])
        return super().dispatch(request, *args, **kwargs)

    def form_valid(self, form):
        form.save()
        return super().form_valid(form)


class UserDelete(MessageMixin, PermissionRequiredMixin, DeleteView):
    permission_required = 'company.delete_user'
    model = User
    context_object_name = 'user'
    template_name = 'user/delete.html'
    success_url = reverse_lazy('company:user-index')
    success_message = '¡Eliminación Correcta!'
    error_message = '¡Error al eliminar!, INTENTE NUEVAMENTE'


@permission_required('company.change_company')
def company_filter(request: HttpRequest) -> render:
    filtro = CompanyFilter(request.GET, queryset=Company.objects.all())
    return render(request, 'company/filter.html', {'filtro': filtro})


@permission_required('company.change_user')
def user_filter(request: HttpRequest) -> render:
    filtro = UserFilter(request.GET, queryset=User.objects.all())
    return render(request, 'user/filter.html', {'filtro': filtro})
