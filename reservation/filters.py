import django_filters

from .models import Room


class RoomFilter(django_filters.FilterSet):
    name = django_filters.CharFilter(lookup_expr='contains')
    location = django_filters.CharFilter(lookup_expr='contains')

    class Meta:
        model = Room
        fields = ['name', 'location']
