import os

from django.urls import reverse_lazy
from django.shortcuts import render
from django.conf import settings
from django.http import FileResponse, HttpRequest, Http404
from django.contrib.auth.decorators import permission_required
from django.views.generic import CreateView, ListView, DetailView, UpdateView, DeleteView
from django.contrib.auth.mixins import PermissionRequiredMixin

from .models import Area, Section, Gallery, Video, Entry, File, Gazette
from .filters import AreaFilter, GazetteFilter, VideoFilter, GalleryFilter, SectionFilter
from major.mixin import MessageMixin


# Create your views here.
class AreaCreate(MessageMixin, PermissionRequiredMixin, CreateView):
    permission_required = 'management.add_area'
    model = Area
    fields = ['name', 'bg', 'icon', 'company']
    template_name = 'area/create.html'
    success_url = reverse_lazy('management:area-index')
    success_message = '¡Se Creo el Área Correctamente!'
    error_message = '¡Error al crear el área!, INTENTE NUEVAMENTE'


class AreaList(PermissionRequiredMixin, ListView):
    permission_required = 'management.view_area'
    model = Area
    ordering = 'name'
    template_name = 'area/index.html'
    context_object_name = 'areas'
    paginate_by = 5


class AreaDetail(PermissionRequiredMixin, DetailView):
    permission_required = 'management.view_area'
    model = Area
    template_name = 'area/detail.html'
    context_object_name = 'area'


class AreaUpdate(MessageMixin, PermissionRequiredMixin, UpdateView):
    permission_required = 'management.change_area'
    model = Area
    fields = ['name', 'bg', 'icon', 'company']
    template_name = 'area/update.html'
    context_object_name = 'area'
    success_url = reverse_lazy('management:area-index')
    success_message = '¡Modificación Correcta!'
    error_message = '¡Error al modificar!, INTENTE NUEVAMENTE'

    def form_valid(self, form):
        old_instance: Area = self.get_object()

        if 'bg' in self.request.FILES:
            if old_instance.bg:
                os.remove(old_instance.bg.path)

        return super().form_valid(form)


class AreaDelete(MessageMixin, PermissionRequiredMixin, DeleteView):
    permission_required = 'management.delete_area'
    model = Area
    template_name = 'area/delete.html'
    context_object_name = 'area'
    success_url = reverse_lazy('management:area-index')
    success_message = '¡Eliminación Correcta!'
    error_message = '¡Error al eliminar!, INTENTE NUEVAMENTE'

    def form_valid(self, form):
        instance: Area = self.get_object()

        if instance.bg:
            os.remove(instance.bg.path)

        return super().form_valid(form)


class GazetteCreate(MessageMixin, PermissionRequiredMixin, CreateView):
    permission_required = 'management.add_gazette'
    model = Gazette
    fields = ['name', 'uri_file', 'company']
    template_name = 'gazette/create.html'
    success_url = reverse_lazy('management:gazette-index')
    success_message = '¡Se Agrego La Gaceta Correctamente!'
    error_message = '¡Error al agregar una gaceta!, INTENTE NUEVAMENTE'


class GazetteList(PermissionRequiredMixin, ListView):
    permission_required = 'management.view_gazette'
    model = Gazette
    context_object_name = 'gazettes'
    ordering = '-created_at'
    paginate_by = 5

    def get_template_names(self):
        user = self.request.user
        if user.has_perm('management.change_gazette') and user.has_perm('management.delete_gazette'):
            return 'gazette/index.html'
        else:
            return 'gazette/index2.html'


class GazetteDetail(PermissionRequiredMixin, DetailView):
    permission_required = 'management.view_gazette'
    model = Gazette
    context_object_name = 'gazette'
    template_name = 'gazette/detail.html'


class GazetteUpdate(MessageMixin, PermissionRequiredMixin, UpdateView):
    permission_required = 'management.change_gazette'
    model = Gazette
    fields = ['name', 'uri_file', 'company']
    context_object_name = 'gazette'
    template_name = 'gazette/update.html'
    success_url = reverse_lazy('management:gazette-index')
    success_message = '¡Modificación Correcta!'
    error_message = '¡Error al modificar!, INTENTE NUEVAMENTE'

    def form_valid(self, form):
        instance: Gazette = self.get_object()

        if 'uri_file' in self.request.FILES:
            if instance.uri_file:
                os.remove(instance.uri_file.path)

        return super().form_valid(form)


class GazetteDelete(MessageMixin, PermissionRequiredMixin, DeleteView):
    permission_required = 'management.delete_gazette'
    model = Gazette
    context_object_name = 'gazette'
    template_name = 'gazette/delete.html'
    success_url = reverse_lazy('management:gazette-index')
    success_message = '¡Eliminación Correcta!'
    error_message = '¡Error al eliminar!, INTENTE NUEVAMENTE'

    def form_valid(self, form):
        instance: Gazette = self.get_object()

        if instance.uri_file:
            os.remove(instance.uri_file.path)

        return super().form_valid(form)


class SectionCreate(MessageMixin, PermissionRequiredMixin, CreateView):
    permission_required = 'management.add_section'
    model = Section
    fields = ['name', 'bg', 'area']
    template_name = 'section/create.html'
    success_url = reverse_lazy('management:section-index')
    success_message = '¡Se Creo La Sección Correctamente!'
    error_message = '¡Error al crear la sección!, INTENTE NUEVAMENTE'

    def get_form(self, form_class=None):
        form = super().get_form(form_class)
        user_areas = self.request.user.areas.all().values_list('pk', flat=True)

        if user_areas:
            areas = Area.objects.filter(pk__in=user_areas)
        else:
            areas = Area.objects.order_by('name')

        form.fields['area'].queryset = areas
        return form


class SectionList(PermissionRequiredMixin, ListView):
    permission_required = 'management.view_section'
    model = Section
    ordering = '-name'
    template_name = 'section/index.html'
    context_object_name = 'sections'
    paginate_by = 5

    def get_context_data(self, *, object_list=None, **kwargs):
        context = super().get_context_data(**kwargs)
        user_area = self.request.user.areas.all()

        if user_area:
            sections = Section.objects.filter(area__in=user_area)
            context['sections'] = sections

        return context


class SectionDetail(PermissionRequiredMixin, DetailView):
    permission_required = 'management.view_section'
    model = Section
    context_object_name = 'section'
    template_name = 'section/detail.html'


class SectionUpdate(MessageMixin, PermissionRequiredMixin, UpdateView):
    permission_required = 'management.change_section'
    model = Section
    fields = ['name', 'bg', 'area']
    context_object_name = 'section'
    template_name = 'section/update.html'
    success_url = reverse_lazy('management:section-index')
    success_message = '¡Modificación Correcta!'
    error_message = '¡Error al modificar!, INTENTE NUEVAMENTE'

    def form_valid(self, form):
        instance: Section = self.get_object()

        if 'bg' in self.request.FILES:
            if instance.bg:
                os.remove(instance.bg.path)

        return super().form_valid(form)

    def get_form(self, form_class=None):
        form = super().get_form(form_class)
        areas_user = self.request.user.areas.all()

        if areas_user:
            form.fields['area'].queryset = areas_user

        return form


class SectionDelete(MessageMixin, PermissionRequiredMixin, DeleteView):
    permission_required = 'management.delete_section'
    model = Section
    context_object_name = 'section'
    template_name = 'section/delete.html'
    success_url = reverse_lazy('management:section-index')
    success_message = '¡Eliminación Correcta!'
    error_message = '¡Error al eliminar!, INTENTE NUEVAMENTE'

    def form_valid(self, form):
        instance: Section = self.get_object()

        if instance.bg:
            os.remove(instance.bg.path)

        return super().form_valid(form)


class GalleryCreate(MessageMixin, PermissionRequiredMixin, CreateView):
    permission_required = 'management.add_gallery'
    model = Gallery
    fields = ['name', 'uri_img', 'area']
    template_name = 'gallery/create.html'
    success_url = reverse_lazy('management:gallery-index')
    success_message = '¡Se Agrego A La Galería Correcta!'
    error_message = '¡Error al agregar en la galería!, INTENTE NUEVAMENTE'

    def get_form(self, form_class=None):
        form = super().get_form(form_class)
        areas_user = self.request.user.areas.all().values_list('pk', flat=True)

        if areas_user:
            area = Area.objects.filter(pk__in=areas_user)
            form.fields['area'].queryset = area

        return form


class GalleryList(PermissionRequiredMixin, ListView):
    permission_required = ['management.view_gallery']
    model = Gallery
    context_object_name = 'images'
    ordering = '-name'
    paginate_by = 5

    def get_context_data(self, *, object_list=None, **kwargs):
        context = super().get_context_data(**kwargs)
        areas_user = self.request.user.areas.all()

        if areas_user:
            images = Gallery.objects.filter(area__in=areas_user)
            context['images'] = images

        return context

    def get_template_names(self):
        user = self.request.user
        if user.has_perm('management.change_gallery') and user.has_perm('management.delete_gallery'):
            return 'gallery/index.html'
        else:
            return 'gallery/index2.html'


class GalleryDetail(PermissionRequiredMixin, DetailView):
    permission_required = 'management.view_gallery'
    model = Gallery
    context_object_name = 'image'
    template_name = 'gallery/detail.html'


class GalleryUpdate(MessageMixin, PermissionRequiredMixin, UpdateView):
    permission_required = 'management.change_gallery'
    model = Gallery
    fields = ['name', 'uri_img']
    context_object_name = 'image'
    template_name = 'gallery/update.html'
    success_url = reverse_lazy('management:gallery-index')
    success_message = '¡Modificación Correcta!'
    error_message = '¡Error al modificar!, INTENTE NUEVAMENTE'

    def form_valid(self, form):
        old_instance: Gallery = self.get_object()

        if 'uri_img' in self.request.FILES:
            if old_instance.uri_img:
                os.remove(old_instance.uri_img.path)

        return super().form_valid(form)


class GalleryDelete(PermissionRequiredMixin, DeleteView):
    permission_required = 'management.delete_gallery'
    model = Gallery
    context_object_name = 'image'
    template_name = 'gallery/delete.html'
    success_url = reverse_lazy('management:gallery-index')
    success_message = '¡Eliminación Correcta!'
    error_message = '¡Error al eliminar!, INTENTE NUEVAMENTE'

    def form_valid(self, form):
        old_instance: Gallery = self.get_object()

        if old_instance.uri_img:
            os.remove(old_instance.uri_img.path)

        return super().form_valid(form)


class VideoCreate(MessageMixin, PermissionRequiredMixin, CreateView):
    permission_required = 'management.add_video'
    model = Video
    fields = ['name', 'uri_video', 'description', 'area']
    template_name = 'video/create.html'
    success_url = reverse_lazy('management:video-index')
    success_message = '¡Se Agrego El Video Correctamente!'
    error_message = '¡Error al cargar el video!, INTENTE NUEVAMENTE'

    def get_form(self, form_class=None):
        form = super().get_form(form_class)
        areas_user = self.request.user.areas.all().values_list('pk', flat=True)

        if areas_user:
            area = Area.objects.filter(pk__in=areas_user)
            form.fields['area'].queryset = area

        return form


class VideoList(PermissionRequiredMixin, ListView):
    permission_required = 'management.view_video'
    model = Video
    context_object_name = 'videos'
    ordering = '-created_at'
    paginate_by = 5

    def get_context_data(self, *, object_list=None, **kwargs):
        context = super().get_context_data(**kwargs)
        areas_user = self.request.user.areas.all()

        if areas_user:
            videos = Video.objects.filter(area__in=areas_user)
            context['videos'] = videos

        return context

    def get_template_names(self):
        user = self.request.user
        if user.has_perm('management.change_video') and user.has_perm('management.delete_video'):
            return 'video/index.html'
        else:
            return 'video/index2.html'


class VideoDetail(PermissionRequiredMixin, DetailView):
    permission_required = 'management.view_video'
    model = Video
    context_object_name = 'video'
    template_name = 'video/detail.html'


class VideoUpdate(MessageMixin, PermissionRequiredMixin, UpdateView):
    permission_required = 'management.change_video'
    model = Video
    fields = ['name', 'uri_video', 'description']
    context_object_name = 'video'
    template_name = 'video/update.html'
    success_url = reverse_lazy('management:video-index')
    success_message = '¡Modificación Correcta!'
    error_message = '¡Error al modificar!, INTENTE NUEVAMENTE'

    def form_valid(self, form):
        old_instance: Video = self.get_object()

        if 'uri_video' in self.request.FILES:
            if old_instance.uri_video:
                os.remove(old_instance.uri_video.path)

        return super().form_valid(form)


class VideoDelete(MessageMixin, PermissionRequiredMixin, DeleteView):
    permission_required = 'management.delete_video'
    model = Video
    context_object_name = 'video'
    template_name = 'video/delete.html'
    success_url = reverse_lazy('management:video-index')
    success_message = '¡Eliminación Correcta!'
    error_message = '¡Error al eliminar!, INTENTE NUEVAMENTE'

    def form_valid(self, form):
        old_instance: Video = self.get_object()

        if old_instance.uri_video:
            os.remove(old_instance.uri_video.path)

        return super().form_valid(form)


class EntryCreate(MessageMixin, PermissionRequiredMixin, CreateView):
    permission_required = 'management.add_entry'
    model = Entry
    fields = ['name', 'section', 'description']
    template_name = 'entry/create.html'
    success_message = '¡Se Agrego el Grupo Correctamente!'
    error_message = '¡Error al agregar el grupo!, INTENTE NUEVAMENTE'

    def get_form(self, form_class=None):
        form = super().get_form(form_class)
        areas_user = self.request.user.areas.all()

        if areas_user:
            sections = Section.objects.filter(area__in=areas_user)
            form.fields['section'].queryset = sections

        return form

    def get_success_url(self):
        section: Section = Section.objects.get(pk=self.request.POST['section'])
        return reverse_lazy('management:entry-index', args=[section.slug])


class EntryList(PermissionRequiredMixin, ListView):
    permission_required = 'management.view_entry'
    model = Entry
    template_name = 'entry/index.html'
    ordering = '-name'
    paginate_by = 20

    def get_context_data(self, *, object_list=None, **kwargs):
        context = super().get_context_data(**kwargs)
        slug_section = self.kwargs['slug']

        section = Section.objects.get(slug=slug_section)
        context['img'] = section.area.gallery.filter(area=section.area).order_by('-created_at')[:10]
        context['videos'] = section.area.videos.filter(area=section.area).order_by('-created_at')[:10]
        context['entries'] = section.entries.all()
        context['section'] = section

        return context


class EntryDetail(PermissionRequiredMixin, DetailView):
    permission_required = 'management.view_entry'
    model = Entry
    context_object_name = 'entry'
    template_name = 'entry/detail.html'


class EntryUpdate(MessageMixin, PermissionRequiredMixin, UpdateView):
    permission_required = 'management.change_entry'
    model = Entry
    fields = ['name', 'section', 'description']
    context_object_name = 'entry'
    template_name = 'entry/update.html'
    success_message = '¡Modificación Correcta!'
    error_message = '¡Error al modificar!, INTENTE NUEVAMENTE'

    def get_form(self, form_class=None):
        form = super().get_form(form_class)
        areas_user = self.request.user.areas.all()

        if areas_user:
            sections = Section.objects.filter(area__in=areas_user).order_by('name')
            form.fields['section'].queryset = sections

        return form

    def get_success_url(self):
        entry: Entry = self.get_object()
        return reverse_lazy('management:entry-index', args=[entry.section.slug])


class EntryDelete(MessageMixin, PermissionRequiredMixin, DeleteView):
    permission_required = 'management.delete_entry'
    model = Entry
    context_object_name = 'entry'
    template_name = 'entry/delete.html'
    success_message = '¡Eliminación Correcta!'
    error_message = '¡Error al modificar!, INTENTE NUEVAMENTE'

    def get_success_url(self):
        entry: Entry = Entry.objects.get(slug=self.kwargs['slug'])
        return reverse_lazy('management:entry-index', args=[entry.section.slug])


class FileCreate(MessageMixin, PermissionRequiredMixin, CreateView):
    permission_required = 'management.add_file'
    model = File
    fields = ['name', 'uri_file', 'protected', 'entry', 'description']
    template_name = 'file/create.html'
    success_url = reverse_lazy('major:index')
    success_message = '¡Se Agrego El Archivo Correctamente!'
    error_message = '¡Error al agregar el archivo!, INTENTE NUEVAMENTE'

    def get_form(self, form_class=None):
        form = super().get_form(form_class)
        areas_user = self.request.user.areas.all()

        if areas_user:
            entries = Entry.objects.filter(section__area__in=areas_user)
            form.fields['entry'].queryset = entries

        return form


class FileList(PermissionRequiredMixin, ListView):
    permission_required = 'management.view_file'
    model = File
    template_name = 'file/index.html'
    ordering = '-created_at'
    context_object_name = 'files'
    paginate_by = 1

    def get_context_data(self, *, object_list=None, **kwargs):
        context = super().get_context_data(**kwargs)
        slug_entry = self.kwargs['slug']

        entry = Entry.objects.get(slug=slug_entry)
        context['entry'] = entry

        return context

    def get_queryset(self):
        slug_entry = self.kwargs['slug']
        entry = Entry.objects.get(slug=slug_entry)
        files = entry.files.all().order_by(self.ordering)
        return files


class FileDetail(PermissionRequiredMixin, DetailView):
    permission_required = 'management.view_file'
    model = File
    context_object_name = 'file'
    template_name = 'file/detail.html'


class FileUpdate(MessageMixin, PermissionRequiredMixin, UpdateView):
    permission_required = 'management.change_file'
    model = File
    fields = ['name', 'uri_file', 'protected', 'entry', 'description']
    context_object_name = 'file'
    template_name = 'file/update.html'
    success_url = reverse_lazy('major:index')
    success_message = '¡Modificación Correcta!'
    error_message = '¡Error al modificar!, INTENTE NUEVAMENTE'

    def form_valid(self, form):
        instance: File = self.get_object()

        if 'uri_file' in self.request.FILES:
            if instance.uri_file:
                os.remove(instance.uri_file.path)

        return super().form_valid(form)

    def get_form(self, form_class=None):
        form = super().get_form(form_class)
        areas_user: Area = self.request.user.areas.all()
        file = self.get_object()

        if areas_user:
            entries = Entry.objects.filter(section=file.entry.section)
            form.fields['entry'].queryset = entries

        return form


class FileDelete(MessageMixin, PermissionRequiredMixin, DeleteView):
    permission_required = 'management.delete_file'
    model = File
    context_object_name = 'file'
    template_name = 'file/delete.html'
    success_url = reverse_lazy('major:index')
    success_message = '¡Eliminación Correcta!'
    error_message = '¡Error al eliminar!, INTENTE NUEVAMENTE'

    def form_valid(self, form):
        old_instance: File = self.get_object()

        if old_instance.uri_file:
            os.remove(old_instance.uri_file.path)

        return super().form_valid(form)


def videoView(request: HttpRequest) -> render:
    if request.user.is_superuser:
        return render(request, 'video/index2.html', {'areas': Area.objects.all().order_by('name')})

    return render(request, 'video/index2.html')


def galleryView(request: HttpRequest) -> render:
    if request.user.is_superuser:
        return render(request, 'gallery/index2.html', {'areas': Area.objects.all().order_by('name')})

    return render(request, 'gallery/index2.html')


def gazetteView(request: HttpRequest) -> render:
    if request.user.is_superuser:
        return render(request, 'gazette/index2.html',
                      {'gazette': Gazette.objects.filter(company__name__contains='Hispanoamericana').get()})

    return render(request, 'gazette/index2.html')


@permission_required('management.change_area')
def area_filter(request: HttpRequest) -> render:
    filtro = AreaFilter(request.GET, queryset=Area.objects.all())
    return render(request, 'area/filter.html', {'filtro': filtro})


@permission_required('management.change_gazette')
def gazette_filter(request: HttpRequest) -> render:
    filtro = GazetteFilter(request.GET, queryset=Gazette.objects.all())
    return render(request, 'gazette/filter.html', {'filtro': filtro})


@permission_required('management.change_video')
def video_filter(request: HttpRequest) -> render:
    if request.user.is_superuser:
        filtro = VideoFilter(request.GET, Video.objects.all(), request=request)
    else:
        filtro = VideoFilter(request.GET, Video.objects.filter(area__in=request.user.areas.all()), request=request)

    return render(request, 'video/filter.html', {'filtro': filtro})


@permission_required('management.change_gallery')
def gallery_filter(request: HttpRequest) -> render:
    if request.user.is_superuser:
        filtro = GalleryFilter(request.GET, Gallery.objects.all(), request=request)
    else:
        filtro = GalleryFilter(request.GET, Gallery.objects.filter(area__in=request.user.areas.all()), request=request)

    return render(request, 'gallery/filter.html', {'filtro': filtro})


@permission_required('management.change_section')
def section_filter(request: HttpRequest) -> render:
    if request.user.is_superuser:
        filtro = SectionFilter(request.GET, Section.objects.all(), request=request)
    else:
        filtro = SectionFilter(request.GET, Section.objects.filter(area__in=request.user.areas.all()), request=request)

    return render(request, 'section/filter.html', {'filtro': filtro})


@permission_required('management.view_file', raise_exception=True)
def download_original(request: HttpRequest, file_path: str) -> FileResponse:
    # Asegurarse de que la ruta es segura
    full_path = os.path.join(settings.MEDIA_ROOT, file_path)
    if not os.path.exists(full_path) or not os.path.isfile(full_path):
        raise Http404('El archivo no existe')


    f = open(full_path, 'rb')
    return FileResponse(f)
