from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('major.urls')),
    path('', include('management.urls')),
    path('reserve/', include('reservation.urls')),
    path('enterprise/', include('company.urls')),
    path('directory/', include('directory.urls')),
    path('audit/', include('audit.urls'))
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
