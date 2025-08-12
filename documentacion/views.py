from django.shortcuts import render, get_object_or_404, redirect
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib import messages
from django.http import HttpResponse
from django.utils import timezone
from .models import Documento, RevisionDocumento
from .forms import DocumentoForm, RevisionDocumentoForm

class DocumentoListView(LoginRequiredMixin, ListView):
    model = Documento
    template_name = 'documentacion/documento_list.html'
    context_object_name = 'documentos'

    def get_queryset(self):
        return Documento.objects.all().order_by('-fecha_publicacion')

class DocumentoDetailView(LoginRequiredMixin, DetailView):
    model = Documento
    template_name = 'documentacion/documento_detail.html'
    context_object_name = 'documento'

class DocumentoCreateView(LoginRequiredMixin, CreateView):
    model = Documento
    form_class = DocumentoForm
    template_name = 'documentacion/documento_form.html'
    success_url = reverse_lazy('documentacion:list')

class DocumentoUpdateView(LoginRequiredMixin, UpdateView):
    model = Documento
    form_class = DocumentoForm
    template_name = 'documentacion/documento_form.html'
    success_url = reverse_lazy('documentacion:list')

class DocumentoDeleteView(LoginRequiredMixin, DeleteView):
    model = Documento
    template_name = 'documentacion/documento_confirm_delete.html'
    success_url = reverse_lazy('documentacion:list')

class RevisionDocumentoCreateView(LoginRequiredMixin, CreateView):
    model = RevisionDocumento
    form_class = RevisionDocumentoForm
    template_name = 'documentacion/revision_form.html'
    
    def get_success_url(self):
        return reverse_lazy('documentacion:detail', kwargs={'pk': self.object.documento.id})
    
    def get_initial(self):
        initial = super().get_initial()
        documento = get_object_or_404(Documento, pk=self.kwargs['documento_pk'])
        initial['documento'] = documento
        # Sugerir próxima versión
        ultima_version = documento.revisiones.order_by('-fecha').first()
        if ultima_version:
            try:
                version_num = float(ultima_version.version)
                initial['version'] = str(version_num + 0.1)
            except ValueError:
                initial['version'] = "1.0"
        return initial

def descargar_documento(request, pk):
    documento = get_object_or_404(Documento, pk=pk)
    
    if documento.archivo:
        with open(documento.archivo.path, 'rb') as file:
            response = HttpResponse(file.read(), content_type='application/octet-stream')
            response['Content-Disposition'] = f'attachment; filename="{documento.nombre_archivo}"'
            return response
    
    return HttpResponse('El archivo no está disponible', status=404)

def dashboard_documentacion(request):
    hoy = timezone.now().date()
    
    # Documentos próximos a revisión
    documentos_proximos_revision = Documento.objects.filter(
        fecha_proxima_revision__lte=hoy + timezone.timedelta(days=30),
        fecha_proxima_revision__gte=hoy,
        estado='vigente'
    )
    
    # Documentos con revisión vencida
    documentos_revision_vencida = Documento.objects.filter(
        fecha_proxima_revision__lt=hoy,
        estado='vigente'
    )
    
    # Documentos en revisión
    documentos_en_revision = Documento.objects.filter(estado='revision')
    
    context = {
        'documentos_proximos_revision': documentos_proximos_revision,
        'documentos_revision_vencida': documentos_revision_vencida,
        'documentos_en_revision': documentos_en_revision,
    }
    
    return render(request, 'documentacion/dashboard.html', context)