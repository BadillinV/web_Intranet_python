import django_filters

from company.models import Company
from .models import Area, Gazette, Video, Gallery, Section


class AreaFilter(django_filters.FilterSet):
    name = django_filters.CharFilter(lookup_expr='contains')
    company = django_filters.ModelChoiceFilter(queryset=Company.objects.all())

    class Meta:
        model = Area
        fields = ['name', 'company']


class GazetteFilter(django_filters.FilterSet):
    name = django_filters.CharFilter(lookup_expr='contains')
    company = django_filters.ModelChoiceFilter(queryset=Company.objects.all())

    class Meta:
        model = Gazette
        fields = ['name', 'company']


class VideoFilter(django_filters.FilterSet):
    name = django_filters.CharFilter(lookup_expr='contains')
    description = django_filters.CharFilter(lookup_expr='contains')

    def __init__(self, *args, request=None, **kwargs):
        super(VideoFilter, self).__init__(*args, **kwargs)

        if request:
            user = request.user

            if user.is_superuser:
                self.filters['area'].queryset = Area.objects.all()
            else:
                self.filters['area'].queryset = user.areas.all()

    class Meta:
        model = Video
        fields = ['name', 'description', 'area']


class GalleryFilter(django_filters.FilterSet):
    name = django_filters.CharFilter(lookup_expr='contains')

    def __init__(self, *args, request=None, **kwargs):
        super(GalleryFilter, self).__init__(*args, **kwargs)

        if request:
            user = request.user

            if user.is_superuser:
                self.filters['area'].queryset = Area.objects.all()
            else:
                self.filters['area'].queryset = user.areas.all()

    class Meta:
        model = Gallery
        fields = ['name', 'area']


class SectionFilter(django_filters.FilterSet):
    name = django_filters.CharFilter(lookup_expr='contains')

    def __init__(self, *args, request=None, **kwargs):
        super(SectionFilter, self).__init__(*args, **kwargs)

        if request:
            user = request.user

            if user.is_superuser:
                self.filters['area'].queryset = Area.objects.all()
            else:
                self.filters['area'].queryset = user.areas.all()

    class Meta:
        model = Section
        fields = ['name', 'area']
