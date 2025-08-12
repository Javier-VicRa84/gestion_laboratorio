from django.shortcuts import render, get_object_or_404, redirect
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin
from .models import TecnicaAnalitica, CategoriaTecnica

class CategoriaListView(LoginRequiredMixin, ListView):
    model = CategoriaTecnica
    template_name = 'tecnicas/categoria_list.html'
    context_object_name = 'categorias'

class TecnicaListView(LoginRequiredMixin, ListView):
    model = TecnicaAnalitica
    template_name = 'tecnicas/tecnica_list.html'
    context_object_name = 'tecnicas'

class TecnicaDetailView(LoginRequiredMixin, DetailView):
    model = TecnicaAnalitica
    template_name = 'tecnicas/tecnica_detail.html'
    context_object_name = 'tecnica'

class TecnicaCreateView(LoginRequiredMixin, CreateView):
    model = TecnicaAnalitica
    template_name = 'tecnicas/tecnica_form.html'
    fields = ['nombre_parametro', 'metodo', 'categoria', 'formula', 'estado', 'referencias']
    success_url = reverse_lazy('tecnicas:list')

class TecnicaUpdateView(LoginRequiredMixin, UpdateView):
    model = TecnicaAnalitica
    template_name = 'tecnicas/tecnica_form.html'
    fields = ['nombre_parametro', 'metodo', 'categoria', 'formula', 'estado', 'referencias']
    success_url = reverse_lazy('tecnicas:list')

class TecnicaDeleteView(LoginRequiredMixin, DeleteView):
    model = TecnicaAnalitica
    template_name = 'tecnicas/tecnica_confirm_delete.html'
    success_url = reverse_lazy('tecnicas:list')