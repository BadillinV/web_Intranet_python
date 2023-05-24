import pandas as pd
from django.views.generic import CreateView, ListView, DetailView, UpdateView, DeleteView
from django.contrib.auth.mixins import PermissionRequiredMixin
from django.contrib import messages
from django.views import View
from django.shortcuts import render, redirect
from django.http import HttpRequest
from django.urls import reverse_lazy

from .models import Directory
from major.mixin import MessageMixin


class DirectoryCreate(MessageMixin, PermissionRequiredMixin, CreateView):
    permission_required = 'directory.add_directory'
    model = Directory
    fields = ['full_name', 'position', 'email', 'phone', 'mobile', 'ext', 'location', 'company', 'departament']
    template_name = 'directory/create.html'
    success_url = reverse_lazy('directory:directory-index')
    success_message = '¡Se Creo El Contacto Correctamente!'
    error_message = '¡Error al crear al contacto!, INTENTE NUEVAMENTE'


class DirectoryList(PermissionRequiredMixin, ListView):
    permission_required = 'directory.view_directory'
    model = Directory
    context_object_name = 'contacts'
    template_name = 'directory/index.html'
    ordering = 'pk'


class DirectoryDetail(PermissionRequiredMixin, DetailView):
    permission_required = 'directory.view_directory'
    model = Directory
    context_object_name = 'contact'
    template_name = 'directory/detail.html'


class DirectoryUpdate(MessageMixin, PermissionRequiredMixin, UpdateView):
    permission_required = 'directory.change_directory'
    model = Directory
    fields = ['full_name', 'position', 'email', 'phone', 'mobile', 'ext', 'location', 'company', 'departament']
    context_object_name = 'contact'
    template_name = 'directory/update.html'
    success_url = reverse_lazy('directory:directory-index')
    success_message = '¡Modificación Correcta!'
    error_message = '¡Error al modificar!, INTENTE NUEVAMENTE'


class DirectoryDelete(MessageMixin, PermissionRequiredMixin, DeleteView):
    permission_required = 'directory.delete_directory'
    model = Directory
    context_object_name = 'contact'
    template_name = 'directory/delete.html'
    success_url = reverse_lazy('directory:directory-index')
    success_message = '¡Eliminación Correcta!'
    error_message = '¡Error al eliminar!, INTENTE NUEVAMENTE'


class BulkLoad(MessageMixin, PermissionRequiredMixin, View):
    permission_required = 'directory.add_directory'
    success_message = '¡Importación Correcta!'
    error_message = '¡Error al importar!, INTENTE NUEVAMENTE'

    @staticmethod
    def get(request: HttpRequest) -> render:
        return render(request, 'directory/bulk_load.html')

    @staticmethod
    def post(request: HttpRequest) -> render:
        file = request.FILES['file']
        clear = bool(request.POST.get('clear'))
        data = pd.read_csv(file, dtype={'telephone': str, 'extent': str}, keep_default_na=False)
        success = 0
        error = 0

        if clear:
            Directory.objects.all().delete()

        for i, row in data.iterrows():
            # noinspection PyBroadException
            try:
                Directory.objects.create(full_name=row['name'], location=row['location'], company=row['company'],
                                         position=row['position'], email=row['email'], phone=row['telephone'],
                                         ext=row['extent'], mobile=row['mobile'], departament=row['departament'])
                success += 1
            except:
                error += 1

        messages.info(request, f'Se han creado {success} registros correctamente y {error} han fallado.')
        return redirect('directory:directory-index')
