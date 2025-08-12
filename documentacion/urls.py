from django.urls import path
from . import views

app_name = 'documentacion'

urlpatterns = [
    path('', views.dashboard_documentacion, name='dashboard'),
    path('documentos/', views.DocumentoListView.as_view(), name='list'),
    path('documentos/crear/', views.DocumentoCreateView.as_view(), name='create'),
    path('documentos/<int:pk>/', views.DocumentoDetailView.as_view(), name='detail'),
    path('documentos/<int:pk>/editar/', views.DocumentoUpdateView.as_view(), name='update'),
    path('documentos/<int:pk>/eliminar/', views.DocumentoDeleteView.as_view(), name='delete'),
    path('documentos/<int:pk>/descargar/', views.descargar_documento, name='descargar'),
    path('documentos/<int:documento_pk>/revision/crear/', views.RevisionDocumentoCreateView.as_view(), name='revision_create'),
]