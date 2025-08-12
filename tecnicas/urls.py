from django.urls import path
from . import views

app_name = 'tecnicas'

urlpatterns = [
    path('', views.TecnicaListView.as_view(), name='list'),
    path('crear/', views.TecnicaCreateView.as_view(), name='create'),
    path('<int:pk>/', views.TecnicaDetailView.as_view(), name='detail'),
    path('<int:pk>/editar/', views.TecnicaUpdateView.as_view(), name='update'),
    path('<int:pk>/eliminar/', views.TecnicaDeleteView.as_view(), name='delete'),
]