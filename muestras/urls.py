from django.urls import path
from . import views

app_name = 'muestras'

urlpatterns = [
    path('', views.MuestraListView.as_view(), name='list'),
    path('crear/', views.MuestraCreateView.as_view(), name='create'),
    path('<int:pk>/', views.MuestraDetailView.as_view(), name='detail'),
    path('<int:pk>/editar/', views.MuestraUpdateView.as_view(), name='update'),
    path('<int:pk>/eliminar/', views.MuestraDeleteView.as_view(), name='delete'),
]