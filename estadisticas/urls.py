from django.urls import path
from .views import EstadisticasView  # Importación correcta

urlpatterns = [
    path('', EstadisticasView.as_view(), name='dashboard'),
]