from django.urls import path
from . import views

app_name = 'calidad'

urlpatterns = [
    path('', views.dashboard_calidad, name='dashboard'),
    path('equipos/', views.EquipoListView.as_view(), name='list'),
    path('equipos/crear/', views.EquipoCreateView.as_view(), name='equipo_create'),
    path('equipos/<int:pk>/', views.EquipoDetailView.as_view(), name='equipo_detail'),
    path('equipos/<int:pk>/editar/', views.EquipoUpdateView.as_view(), name='equipo_update'),
    path('equipos/<int:pk>/eliminar/', views.EquipoDeleteView.as_view(), name='equipo_delete'),
    path('calibraciones/', views.CalibracionListView.as_view(), name='calibracion_list'),
    path('calibraciones/crear/', views.CalibracionCreateView.as_view(), name='calibracion_create'),
    path('calibraciones/<int:pk>/editar/', views.CalibracionUpdateView.as_view(), name='calibracion_update'),
    path('calibraciones/<int:pk>/eliminar/', views.CalibracionDeleteView.as_view(), name='calibracion_delete'),
    path('mantenimientos/', views.MantenimientoListView.as_view(), name='mantenimiento_list'),
    path('mantenimientos/crear/', views.MantenimientoCreateView.as_view(), name='mantenimiento_create'),
    path('mantenimientos/<int:pk>/editar/', views.MantenimientoUpdateView.as_view(), name='mantenimiento_update'),
    path('mantenimientos/<int:pk>/eliminar/', views.MantenimientoDeleteView.as_view(), name='mantenimiento_delete'),
]