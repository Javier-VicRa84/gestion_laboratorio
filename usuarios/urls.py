from django.urls import path
from . import views

app_name = 'usuarios'

urlpatterns = [
    path('profile/', views.ProfileView.as_view(), name='profile'),
]