from django.urls import path
from . import views

app_name = 'inventario'

urlpatterns = [
    path('', views.dashboard_inventario, name='dashboard'),
    path('proveedores/', views.ProveedorListView.as_view(), name='proveedor_list'),
    path('proveedores/crear/', views.ProveedorCreateView.as_view(), name='proveedor_create'),
    path('proveedores/<int:pk>/editar/', views.ProveedorUpdateView.as_view(), name='proveedor_update'),
    path('proveedores/<int:pk>/eliminar/', views.ProveedorDeleteView.as_view(), name='proveedor_delete'),
    path('insumos/', views.InsumoListView.as_view(), name='insumo_list'),
    path('insumos/<int:pk>/', views.InsumoDetailView.as_view(), name='insumo_detail'),
    path('insumos/crear/', views.InsumoCreateView.as_view(), name='insumo_create'),
    path('insumos/<int:pk>/editar/', views.InsumoUpdateView.as_view(), name='insumo_update'),
    path('insumos/<int:pk>/eliminar/', views.InsumoDeleteView.as_view(), name='insumo_delete'),
    path('lotes/', views.LoteListView.as_view(), name='lote_list'),
    path('lotes/crear/', views.LoteCreateView.as_view(), name='lote_create'),
    path('lotes/<int:pk>/editar/', views.LoteUpdateView.as_view(), name='lote_update'),
    path('lotes/<int:pk>/eliminar/', views.LoteDeleteView.as_view(), name='lote_delete'),
    path('movimientos/crear/', views.MovimientoInventarioCreateView.as_view(), name='movimiento_create'),
]