from django.shortcuts import render, get_object_or_404, redirect
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib import messages
from django.db.models import Sum
from django.utils import timezone
from .models import Proveedor, Insumo, Lote, MovimientoInventario
from .forms import ProveedorForm, InsumoForm, LoteForm, MovimientoInventarioForm

class ProveedorListView(LoginRequiredMixin, ListView):
    model = Proveedor
    template_name = 'inventario/proveedor_list.html'
    context_object_name = 'proveedores'

class ProveedorCreateView(LoginRequiredMixin, CreateView):
    model = Proveedor
    form_class = ProveedorForm
    template_name = 'inventario/proveedor_form.html'
    success_url = reverse_lazy('inventario:proveedor_list')

class ProveedorUpdateView(LoginRequiredMixin, UpdateView):
    model = Proveedor
    form_class = ProveedorForm
    template_name = 'inventario/proveedor_form.html'
    success_url = reverse_lazy('inventario:proveedor_list')

class ProveedorDeleteView(LoginRequiredMixin, DeleteView):
    model = Proveedor
    template_name = 'inventario/proveedor_confirm_delete.html'
    success_url = reverse_lazy('inventario:proveedor_list')

class InsumoListView(LoginRequiredMixin, ListView):
    model = Insumo
    template_name = 'inventario/insumo_list.html'
    context_object_name = 'insumos'

    def get_queryset(self):
        return Insumo.objects.select_related('proveedor').prefetch_related('lotes')

class InsumoDetailView(LoginRequiredMixin, DetailView):
    model = Insumo
    template_name = 'inventario/insumo_detail.html'
    context_object_name = 'insumo'

class InsumoCreateView(LoginRequiredMixin, CreateView):
    model = Insumo
    form_class = InsumoForm
    template_name = 'inventario/insumo_form.html'
    success_url = reverse_lazy('inventario:insumo_list')

class InsumoUpdateView(LoginRequiredMixin, UpdateView):
    model = Insumo
    form_class = InsumoForm
    template_name = 'inventario/insumo_form.html'
    success_url = reverse_lazy('inventario:insumo_list')

class InsumoDeleteView(LoginRequiredMixin, DeleteView):
    model = Insumo
    template_name = 'inventario/insumo_confirm_delete.html'
    success_url = reverse_lazy('inventario:insumo_list')

class LoteListView(LoginRequiredMixin, ListView):
    model = Lote
    template_name = 'inventario/lote_list.html'
    context_object_name = 'lotes'

    def get_queryset(self):
        return Lote.objects.select_related('insumo', 'insumo__proveedor').order_by('-fecha_ingreso')

class LoteCreateView(LoginRequiredMixin, CreateView):
    model = Lote
    form_class = LoteForm
    template_name = 'inventario/lote_form.html'
    success_url = reverse_lazy('inventario:lote_list')

class LoteUpdateView(LoginRequiredMixin, UpdateView):
    model = Lote
    form_class = LoteForm
    template_name = 'inventario/lote_form.html'
    success_url = reverse_lazy('inventario:lote_list')

class LoteDeleteView(LoginRequiredMixin, DeleteView):
    model = Lote
    template_name = 'inventario/lote_confirm_delete.html'
    success_url = reverse_lazy('inventario:lote_list')

class MovimientoInventarioCreateView(LoginRequiredMixin, CreateView):
    model = MovimientoInventario
    form_class = MovimientoInventarioForm
    template_name = 'inventario/movimiento_form.html'
    
    def get_success_url(self):
        return reverse_lazy('inventario:insumo_detail', kwargs={'pk': self.object.lote.insumo.id})
    
    def form_valid(self, form):
        response = super().form_valid(form)
        # Actualizar stock del lote
        lote = self.object.lote
        if self.object.tipo == 'entrada':
            lote.cantidad += self.object.cantidad
        elif self.object.tipo == 'salida':
            if lote.cantidad >= self.object.cantidad:
                lote.cantidad -= self.object.cantidad
            else:
                messages.error(self.request, 'No hay suficiente stock para esta salida')
                return self.form_invalid(form)
        elif self.object.tipo == 'ajuste':
            lote.cantidad = self.object.cantidad
        lote.save()
        messages.success(self.request, 'Movimiento registrado correctamente')
        return response

def dashboard_inventario(request):
    hoy = timezone.now().date()
    
    # Insumos con stock bajo
    insumos_stock_bajo = []
    for insumo in Insumo.objects.all():
        if insumo.stock_total < 10:  # Umbral de stock bajo
            insumos_stock_bajo.append(insumo)
    
    # Lotes próximos a vencer
    lotes_proximos_vencer = Lote.objects.filter(
        fecha_vencimiento__lte=hoy + timezone.timedelta(days=30),
        fecha_vencimiento__gte=hoy,
        cantidad__gt=0
    )
    
    # Lotes vencidos
    lotes_vencidos = Lote.objects.filter(
        fecha_vencimiento__lt=hoy,
        cantidad__gt=0
    )
    
    # Últimos movimientos
    ultimos_movimientos = MovimientoInventario.objects.all()[:10]
    
    context = {
        'insumos_stock_bajo': insumos_stock_bajo,
        'lotes_proximos_vencer': lotes_proximos_vencer,
        'lotes_vencidos': lotes_vencidos,
        'ultimos_movimientos': ultimos_movimientos,
    }
    
    return render(request, 'inventario/dashboard.html', context)