from django.urls import path
from . import views

app_name = 'reportes'

urlpatterns = [
    path('', views.ReporteListView.as_view(), name='list'),
    path('crear/', views.ReporteCreateView.as_view(), name='create'),
    path('<int:pk>/', views.ReporteDetailView.as_view(), name='detail'),
    path('<int:pk>/eliminar/', views.ReporteDeleteView.as_view(), name='delete'),
    path('<int:pk>/descargar/', views.descargar_reporte, name='descargar'),
]