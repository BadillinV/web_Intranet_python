from django.contrib import admin

from .models import Company, User


class CompanyAdmin(admin.ModelAdmin):
    list_display = ('slug', 'name')


# Register your models here.
admin.site.register(Company, CompanyAdmin)
admin.site.register(User)
