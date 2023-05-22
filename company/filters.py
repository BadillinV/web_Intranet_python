import django_filters

from .models import Company, User


class CompanyFilter(django_filters.FilterSet):
    name = django_filters.CharFilter(lookup_expr='contains')

    class Meta:
        model = Company
        fields = ['name']


class UserFilter(django_filters.FilterSet):
    username = django_filters.CharFilter(lookup_expr='contains')
    first_name = django_filters.CharFilter(lookup_expr='contains')
    last_name = django_filters.CharFilter(lookup_expr='contains')
    email = django_filters.CharFilter(lookup_expr='contains')
    company = django_filters.ModelChoiceFilter(queryset=Company.objects.all())

    class Meta:
        model = User
        fields = ['username', 'first_name', 'last_name', 'email', 'company']
