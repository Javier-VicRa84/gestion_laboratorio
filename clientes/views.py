from django.shortcuts import render, get_object_or_404, redirect
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.db import transaction
from .models import Cliente
from .forms import ClienteForm, ContactoTecnicoFormSet

class ClienteListView(ListView):
    model = Cliente
    template_name = 'clientes/cliente_list.html'
    context_object_name = 'clientes'

class ClienteDetailView(DetailView):
    model = Cliente
    template_name = 'clientes/cliente_detail.html'
    context_object_name = 'cliente'

class ClienteCreateView(CreateView):
    model = Cliente
    form_class = ClienteForm
    template_name = 'clientes/cliente_form.html'
    success_url = reverse_lazy('clientes:list')

    def get_context_data(self, **kwargs):
        data = super().get_context_data(**kwargs)
        if self.request.POST:
            data['contactos'] = ContactoTecnicoFormSet(self.request.POST)
        else:
            data['contactos'] = ContactoTecnicoFormSet()
        return data

    def form_valid(self, form):
        context = self.get_context_data()
        contactos = context['contactos']
        with transaction.atomic():
            self.object = form.save()
            if contactos.is_valid():
                contactos.instance = self.object
                contactos.save()
        return super().form_valid(form)

class ClienteUpdateView(UpdateView):
    model = Cliente
    form_class = ClienteForm
    template_name = 'clientes/cliente_form.html'
    success_url = reverse_lazy('clientes:list')

    def get_context_data(self, **kwargs):
        data = super().get_context_data(**kwargs)
        if self.request.POST:
            data['contactos'] = ContactoTecnicoFormSet(self.request.POST, instance=self.object)
        else:
            data['contactos'] = ContactoTecnicoFormSet(instance=self.object)
        return data

    def form_valid(self, form):
        context = self.get_context_data()
        contactos = context['contactos']
        with transaction.atomic():
            self.object = form.save()
            if contactos.is_valid():
                contactos.instance = self.object
                contactos.save()
        return super().form_valid(form)

class ClienteDeleteView(DeleteView):
    model = Cliente
    template_name = 'clientes/cliente_confirm_delete.html'
    success_url = reverse_lazy('clientes:list')