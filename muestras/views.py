from django.shortcuts import render, get_object_or_404, redirect
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.db import transaction
from django.contrib.auth.mixins import LoginRequiredMixin
from .models import Muestra
from .forms import MuestraForm, AnalisisSolicitadoFormSet

class MuestraListView(LoginRequiredMixin, ListView):
    model = Muestra
    template_name = 'muestras/muestra_list.html'
    context_object_name = 'muestras'

class MuestraDetailView(LoginRequiredMixin, DetailView):
    model = Muestra
    template_name = 'muestras/muestra_detail.html'
    context_object_name = 'muestra'

class MuestraCreateView(LoginRequiredMixin, CreateView):
    model = Muestra
    form_class = MuestraForm
    template_name = 'muestras/muestra_form.html'
    success_url = reverse_lazy('muestras:list')

    def get_context_data(self, **kwargs):
        data = super().get_context_data(**kwargs)
        if self.request.POST:
            data['analisis'] = AnalisisSolicitadoFormSet(self.request.POST)
        else:
            data['analisis'] = AnalisisSolicitadoFormSet()
        return data

    def form_valid(self, form):
        context = self.get_context_data()
        analisis = context['analisis']
        with transaction.atomic():
            self.object = form.save()
            if analisis.is_valid():
                analisis.instance = self.object
                analisis.save()
        return super().form_valid(form)

class MuestraUpdateView(LoginRequiredMixin, UpdateView):
    model = Muestra
    form_class = MuestraForm
    template_name = 'muestras/muestra_form.html'
    success_url = reverse_lazy('muestras:list')

    def get_context_data(self, **kwargs):
        data = super().get_context_data(**kwargs)
        if self.request.POST:
            data['analisis'] = AnalisisSolicitadoFormSet(self.request.POST, instance=self.object)
        else:
            data['analisis'] = AnalisisSolicitadoFormSet(instance=self.object)
        return data

    def form_valid(self, form):
        context = self.get_context_data()
        analisis = context['analisis']
        with transaction.atomic():
            self.object = form.save()
            if analisis.is_valid():
                analisis.instance = self.object
                analisis.save()
        return super().form_valid(form)

class MuestraDeleteView(LoginRequiredMixin, DeleteView):
    model = Muestra
    template_name = 'muestras/muestra_confirm_delete.html'
    success_url = reverse_lazy('muestras:list')