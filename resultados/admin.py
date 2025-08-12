from django.contrib import admin
from .models import ResultadoAnalisis, ValorVariable

class ValorInline(admin.TabularInline):
    model = ValorVariable
    extra = 3

@admin.register(ResultadoAnalisis)
class ResultadoAnalisisAdmin(admin.ModelAdmin):
    list_display = ('muestra', 'tecnica', 'estado', 'analista', 'fecha_registro')
    list_filter = ('estado', 'tecnica__categoria', 'fecha_registro')
    search_fields = ('muestra__codigo', 'tecnica__nombre_parametro')
    inlines = [ValorInline]
    readonly_fields = ('fecha_registro', 'fecha_validacion')