from django.urls import path
from . import views

app_name = 'resultados'

urlpatterns = [
    path('', views.ResultadoAnalisisListView.as_view(), name='list'),
    path('crear/', views.ResultadoAnalisisCreateView.as_view(), name='create'),
    path('<int:pk>/', views.ResultadoAnalisisDetailView.as_view(), name='detail'),
    path('<int:pk>/editar/', views.ResultadoAnalisisUpdateView.as_view(), name='update'),
    path('<int:pk>/eliminar/', views.ResultadoAnalisisDeleteView.as_view(), name='delete'),
]