from django.shortcuts import render, get_object_or_404, redirect
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib import messages
from django.db import transaction
from .models import ResultadoAnalisis, ValorVariable
from muestras.models import Muestra
from tecnicas.models import TecnicaAnalitica

class ResultadoAnalisisListView(LoginRequiredMixin, ListView):
    model = ResultadoAnalisis
    template_name = 'resultados/resultado_list.html'
    context_object_name = 'resultados'

    def get_queryset(self):
        return ResultadoAnalisis.objects.select_related('muestra', 'muestra__cliente', 'tecnica', 'analista')

class ResultadoAnalisisDetailView(LoginRequiredMixin, DetailView):
    model = ResultadoAnalisis
    template_name = 'resultados/resultado_detail.html'
    context_object_name = 'resultado'

class ResultadoAnalisisCreateView(LoginRequiredMixin, CreateView):
    model = ResultadoAnalisis
    template_name = 'resultados/resultado_form.html'
    fields = ['muestra', 'tecnica', 'observaciones']
    success_url = reverse_lazy('resultados:list')

    def get_context_data(self, **kwargs):
        data = super().get_context_data(**kwargs)
        if self.request.POST:
            data['valores'] = ValorVariableFormSet(self.request.POST)
        else:
            data['valores'] = ValorVariableFormSet()
        return data

    def form_valid(self, form):
        context = self.get_context_data()
        valores = context['valores']
        with transaction.atomic():
            self.object = form.save()
            if valores.is_valid():
                valores.instance = self.object
                valores.save()
        messages.success(self.request, 'Resultado registrado correctamente')
        return super().form_valid(form)

class ResultadoAnalisisUpdateView(LoginRequiredMixin, UpdateView):
    model = ResultadoAnalisis
    template_name = 'resultados/resultado_form.html'
    fields = ['muestra', 'tecnica', 'estado', 'observaciones']
    success_url = reverse_lazy('resultados:list')

    def get_context_data(self, **kwargs):
        data = super().get_context_data(**kwargs)
        if self.request.POST:
            data['valores'] = ValorVariableFormSet(self.request.POST, instance=self.object)
        else:
            data['valores'] = ValorVariableFormSet(instance=self.object)
        return data

    def form_valid(self, form):
        context = self.get_context_data()
        valores = context['valores']
        with transaction.atomic():
            self.object = form.save()
            if valores.is_valid():
                valores.instance = self.object
                valores.save()
        messages.success(self.request, 'Resultado actualizado correctamente')
        return super().form_valid(form)

class ResultadoAnalisisDeleteView(LoginRequiredMixin, DeleteView):
    model = ResultadoAnalisis
    template_name = 'resultados/resultado_confirm_delete.html'
    success_url = reverse_lazy('resultados:list')

    def delete(self, request, *args, **kwargs):
        messages.success(self.request, 'Resultado eliminado correctamente')
        return super().delete(request, *args, **kwargs)

# Importar aquí para evitar importación circular
from django import forms

class ValorVariableForm(forms.ModelForm):
    class Meta:
        model = ValorVariable
        fields = ['variable', 'valor']
        widgets = {
            'variable': forms.TextInput(attrs={'class': 'form-control'}),
            'valor': forms.NumberInput(attrs={'class': 'form-control'}),
        }

ValorVariableFormSet = forms.inlineformset_factory(
    ResultadoAnalisis, 
    ValorVariable, 
    form=ValorVariableForm,
    extra=1,
    can_delete=True
)