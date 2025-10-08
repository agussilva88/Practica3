from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.views.generic import TemplateView


urlpatterns = [
    path('admin/', admin.site.urls),
    path('', TemplateView.as_view(template_name='index.html'), name='index'),
    path('app1/', include(('app1.urls', 'app1'))),
    path('app2/', include(('app2.urls', 'app2'))),
    path('accounts/', include('django.contrib.auth.urls')),
    path('accounts/', include(('accounts.urls', 'accounts'))),
    path('about/', TemplateView.as_view(template_name='about.html'), name='about'),
    path("", include("accounts.urls")), # Rutas de la app accounts


]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)