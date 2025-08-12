from django.shortcuts import render, get_object_or_404, redirect
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib import messages
from django.utils import timezone
from .models import Equipo, Calibracion, Mantenimiento
from .forms import EquipoForm, CalibracionForm, MantenimientoForm

class EquipoListView(LoginRequiredMixin, ListView):
    model = Equipo
    template_name = 'calidad/equipo_list.html'
    context_object_name = 'equipos'

class EquipoDetailView(LoginRequiredMixin, DetailView):
    model = Equipo
    template_name = 'calidad/equipo_detail.html'
    context_object_name = 'equipo'

class EquipoCreateView(LoginRequiredMixin, CreateView):
    model = Equipo
    form_class = EquipoForm
    template_name = 'calidad/equipo_form.html'
    success_url = reverse_lazy('calidad:list')

class EquipoUpdateView(LoginRequiredMixin, UpdateView):
    model = Equipo
    form_class = EquipoForm
    template_name = 'calidad/equipo_form.html'
    success_url = reverse_lazy('calidad:list')

class EquipoDeleteView(LoginRequiredMixin, DeleteView):
    model = Equipo
    template_name = 'calidad/equipo_confirm_delete.html'
    success_url = reverse_lazy('calidad:list')

class CalibracionListView(LoginRequiredMixin, ListView):
    model = Calibracion
    template_name = 'calidad/calibracion_list.html'
    context_object_name = 'calibraciones'

    def get_queryset(self):
        return Calibracion.objects.select_related('equipo').order_by('-fecha')

class CalibracionCreateView(LoginRequiredMixin, CreateView):
    model = Calibracion
    form_class = CalibracionForm
    template_name = 'calidad/calibracion_form.html'
    success_url = reverse_lazy('calidad:calibracion_list')

class CalibracionUpdateView(LoginRequiredMixin, UpdateView):
    model = Calibracion
    form_class = CalibracionForm
    template_name = 'calidad/calibracion_form.html'
    success_url = reverse_lazy('calidad:calibracion_list')

class CalibracionDeleteView(LoginRequiredMixin, DeleteView):
    model = Calibracion
    template_name = 'calidad/calibracion_confirm_delete.html'
    success_url = reverse_lazy('calidad:calibracion_list')

class MantenimientoListView(LoginRequiredMixin, ListView):
    model = Mantenimiento
    template_name = 'calidad/mantenimiento_list.html'
    context_object_name = 'mantenimientos'

    def get_queryset(self):
        return Mantenimiento.objects.select_related('equipo').order_by('-fecha')

class MantenimientoCreateView(LoginRequiredMixin, CreateView):
    model = Mantenimiento
    form_class = MantenimientoForm
    template_name = 'calidad/mantenimiento_form.html'
    success_url = reverse_lazy('calidad:mantenimiento_list')

class MantenimientoUpdateView(LoginRequiredMixin, UpdateView):
    model = Mantenimiento
    form_class = MantenimientoForm
    template_name = 'calidad/mantenimiento_form.html'
    success_url = reverse_lazy('calidad:mantenimiento_list')

class MantenimientoDeleteView(LoginRequiredMixin, DeleteView):
    model = Mantenimiento
    template_name = 'calidad/mantenimiento_confirm_delete.html'
    success_url = reverse_lazy('calidad:mantenimiento_list')

def dashboard_calidad(request):
    hoy = timezone.now().date()
    
    # Equipos que necesitan calibración en los próximos 30 días
    equipos_proximos_calibracion = Equipo.objects.filter(
        calibraciones__proxima_fecha__lte=hoy + timezone.timedelta(days=30),
        calibraciones__proxima_fecha__gte=hoy,
        estado='activo'
    ).distinct()
    
    # Equipos con calibración vencida
    equipos_calibracion_vencida = Equipo.objects.filter(
        calibraciones__proxima_fecha__lt=hoy,
        estado='activo'
    ).distinct()
    
    # Mantenimientos próximos
    mantenimientos_proximos = Mantenimiento.objects.filter(
        proximo_mantenimiento__lte=hoy + timezone.timedelta(days=30),
        proximo_mantenimiento__gte=hoy
    )
    
    context = {
        'equipos_proximos_calibracion': equipos_proximos_calibracion,
        'equipos_calibracion_vencida': equipos_calibracion_vencida,
        'mantenimientos_proximos': mantenimientos_proximos,
    }
    
    return render(request, 'calidad/dashboard.html', context)