from django.contrib import admin
from .models import Muestra, AnalisisSolicitado

class AnalisisInline(admin.TabularInline):
    model = AnalisisSolicitado
    extra = 1

@admin.register(Muestra)
class MuestraAdmin(admin.ModelAdmin):
    list_display = ('codigo', 'cliente', 'tipo', 'fecha_ingreso', 'fecha_estimada_entrega', 'estado', 'responsable_tecnico')
    list_filter = ('tipo', 'estado', 'fecha_ingreso')
    search_fields = ('codigo', 'cliente__razon_social', 'descripcion')
    inlines = [AnalisisInline]
    date_hierarchy = 'fecha_ingreso'
    fieldsets = (
        (None, {
            'fields': ('codigo', 'cliente', 'tipo', 'descripcion')
        }),
        ('Fechas', {
            'fields': ('fecha_ingreso', 'fecha_estimada_entrega')
        }),
        ('Procesamiento', {
            'fields': ('responsable_tecnico', 'estado')
        }),
        ('Observaciones', {
            'fields': ('observaciones',),
            'classes': ('collapse',)
        }),
    )

admin.site.register(AnalisisSolicitado)