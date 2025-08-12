from django.shortcuts import render, get_object_or_404, redirect
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib import messages
from django.http import HttpResponse
from django.template.loader import get_template
from xhtml2pdf import pisa
from django.conf import settings
import os
from .models import Reporte
from .forms import ReporteForm
from .utils import generar_qr_code

class ReporteListView(LoginRequiredMixin, ListView):
    model = Reporte
    template_name = 'reportes/reporte_list.html'
    context_object_name = 'reportes'

    def get_queryset(self):
        return Reporte.objects.select_related('muestra', 'muestra__cliente', 'responsable')

class ReporteDetailView(LoginRequiredMixin, DetailView):
    model = Reporte
    template_name = 'reportes/reporte_detail.html'
    context_object_name = 'reporte'

class ReporteCreateView(LoginRequiredMixin, CreateView):
    model = Reporte
    form_class = ReporteForm
    template_name = 'reportes/reporte_form.html'
    success_url = reverse_lazy('reportes:list')

    def form_valid(self, form):
        response = super().form_valid(form)
        # Generar PDF automáticamente
        self.generar_pdf(self.object)
        messages.success(self.request, 'Reporte generado correctamente')
        return response

    def generar_pdf(self, reporte):
        template = get_template('reportes/reporte_pdf.html')
        context = {
            'reporte': reporte,
            'resultados': reporte.muestra.resultadoanalisis_set.all(),
            'logo_path': os.path.join(settings.MEDIA_ROOT, 'logo', 'logo_laboratorio.png'),
        }
        
        html = template.render(context)
        
        # Crear respuesta PDF
        response = HttpResponse(content_type='application/pdf')
        response['Content-Disposition'] = f'attachment; filename="reporte_{reporte.muestra.codigo}.pdf"'
        
        # Generar PDF
        pisa_status = pisa.CreatePDF(html, dest=response)
        
        if pisa_status.err:
            return HttpResponse('Error al generar PDF: %s' % pisa_status.err)
        
        # Guardar PDF en el modelo
        pdf_path = os.path.join(settings.MEDIA_ROOT, 'reportes', f'reporte_{reporte.id}.pdf')
        with open(pdf_path, 'wb') as f:
            f.write(response.content)
        
        reporte.archivo_pdf.name = f'reportes/reporte_{reporte.id}.pdf'
        reporte.save()
        
        return response

class ReporteDeleteView(LoginRequiredMixin, DeleteView):
    model = Reporte
    template_name = 'reportes/reporte_confirm_delete.html'
    success_url = reverse_lazy('reportes:list')

    def delete(self, request, *args, **kwargs):
        messages.success(self.request, 'Reporte eliminado correctamente')
        return super().delete(request, *args, **kwargs)

def descargar_reporte(request, pk):
    reporte = get_object_or_404(Reporte, pk=pk)
    
    if reporte.archivo_pdf:
        with open(reporte.archivo_pdf.path, 'rb') as pdf:
            response = HttpResponse(pdf.read(), content_type='application/pdf')
            response['Content-Disposition'] = f'attachment; filename="reporte_{reporte.muestra.codigo}.pdf"'
            return response
    
    return HttpResponse('El archivo PDF no está disponible', status=404)