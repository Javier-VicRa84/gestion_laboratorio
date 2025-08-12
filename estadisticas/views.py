from django.views.generic import TemplateView
from django.shortcuts import render
from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import Count, Avg
from django.utils import timezone
from datetime import timedelta
from clientes.models import Cliente
from muestras.models import Muestra
from resultados.models import ResultadoAnalisis
from tecnicas.models import TecnicaAnalitica
from reportes.models import Reporte
from django.db.models import Q

class EstadisticasView(LoginRequiredMixin, TemplateView):  # Herencia corregida
    template_name = 'estadisticas/dashboard.html'
    
    def get(self, request, *args, **kwargs):  # Parámetros añadidos
        # Obtener parámetros de filtro
        fecha_desde = request.GET.get('fecha_desde')
        fecha_hasta = request.GET.get('fecha_hasta')
        cliente_id = request.GET.get('cliente')
        tecnica_id = request.GET.get('tecnica')
        
        # Filtrar por fechas
        if fecha_desde:
            fecha_desde = timezone.datetime.strptime(fecha_desde, '%Y-%m-%d').date()
        else:
            fecha_desde = timezone.now().date() - timedelta(days=30)
            
        if fecha_hasta:
            fecha_hasta = timezone.datetime.strptime(fecha_hasta, '%Y-%m-%d').date()
        else:
            fecha_hasta = timezone.now().date()
        
        # Estadísticas generales
        total_clientes = Cliente.objects.count()
        total_muestras = Muestra.objects.filter(fecha_ingreso__range=[fecha_desde, fecha_hasta]).count()
        total_reportes = Reporte.objects.filter(fecha_emision__range=[fecha_desde, fecha_hasta]).count()
        
        # Muestras por tipo
        muestras_por_tipo = Muestra.objects.filter(
            fecha_ingreso__range=[fecha_desde, fecha_hasta]
        ).values('tipo').annotate(count=Count('id')).order_by('-count')
        
        # Técnicas más solicitadas
        tecnicas_solicitadas = TecnicaAnalitica.objects.annotate(
            count=Count('analisissolicitado')
        ).filter(count__gt=0).order_by('-count')[:10]
        
        # Tiempos promedio de entrega
        tiempos_entrega = Muestra.objects.filter(
            fecha_ingreso__range=[fecha_desde, fecha_hasta],
            estado='validado'
        ).annotate(
            dias_entrega=Avg('fecha_ingreso')
        ).values('cliente__razon_social', 'dias_entrega')
        
        # Aplicar filtros adicionales
        filters = Q()
        if cliente_id:
            filters &= Q(cliente_id=cliente_id)
        if tecnica_id:
            filters &= Q(analisis_solicitados__tecnica_id=tecnica_id)
        
        # Muestras filtradas
        muestras_filtradas = Muestra.objects.filter(
            fecha_ingreso__range=[fecha_desde, fecha_hasta]
        ).filter(filters)
        
        # Resultados por estado
        resultados_por_estado = ResultadoAnalisis.objects.filter(
            muestra__fecha_ingreso__range=[fecha_desde, fecha_hasta]
        ).filter(filters).values('estado').annotate(count=Count('id'))
        
        # Clientes más activos
        clientes_activos = Cliente.objects.annotate(
            num_muestras=Count('muestras', filter=Q(muestras__fecha_ingreso__range=[fecha_desde, fecha_hasta]))
        ).filter(num_muestras__gt=0).order_by('-num_muestras')[:10]
        
        context = {
            'total_clientes': total_clientes,
            'total_muestras': total_muestras,
            'total_reportes': total_reportes,
            'muestras_por_tipo': muestras_por_tipo,
            'tecnicas_solicitadas': tecnicas_solicitadas,
            'tiempos_entrega': tiempos_entrega,
            'resultados_por_estado': resultados_por_estado,
            'clientes_activos': clientes_activos,
            'fecha_desde': fecha_desde.strftime('%Y-%m-%d'),
            'fecha_hasta': fecha_hasta.strftime('%Y-%m-%d'),
            'clientes': Cliente.objects.all(),
            'tecnicas': TecnicaAnalitica.objects.all(),
            'cliente_id': int(cliente_id) if cliente_id else None,
            'tecnica_id': int(tecnica_id) if tecnica_id else None,
        }
        
        return render(request, self.template_name, context)