from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('admin/', admin.site.urls),
    path('clientes/', include('clientes.urls')),
    path('muestras/', include('muestras.urls')),
    path('tecnicas/', include('tecnicas.urls')),
    path('resultados/', include('resultados.urls')),
    path('reportes/', include('reportes.urls')),
    path('calidad/', include('calidad.urls')),
    path('documentacion/', include('documentacion.urls')),
    path('inventario/', include('inventario.urls')),
    path('estadisticas/', include('estadisticas.urls')),
    path('usuarios/', include('usuarios.urls')),
]

# Servir archivos multimedia en desarrollo
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)