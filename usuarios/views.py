from django.shortcuts import render
from django.views.generic import DetailView
from django.contrib.auth.mixins import LoginRequiredMixin
from .models import Usuario

class ProfileView(LoginRequiredMixin, DetailView):
    model = Usuario
    template_name = 'usuarios/profile.html'
    context_object_name = 'usuario'
    
    def get_object(self):
        return self.request.user