from django.contrib import admin
from .models import CategoriaTecnica, TecnicaAnalitica, VariableTecnica

class VariableInline(admin.TabularInline):
    model = VariableTecnica
    extra = 2

@admin.register(TecnicaAnalitica)
class TecnicaAnaliticaAdmin(admin.ModelAdmin):
    list_display = ('nombre_parametro', 'metodo', 'categoria', 'estado', 'fecha_ultima_edicion')
    list_filter = ('categoria', 'estado', 'metodo')
    search_fields = ('nombre_parametro', 'metodo')
    inlines = [VariableInline]
    fieldsets = (
        (None, {
            'fields': ('nombre_parametro', 'metodo', 'categoria', 'estado')
        }),
        ('Fórmula', {
            'fields': ('formula',),
            'classes': ('wide',),
            'description': 'Ej: ({peso_muestra} * {dilucion}) / {volumen_final}'
        }),
        ('Información Adicional', {
            'fields': ('referencias',),
            'classes': ('collapse',)
        }),
    )

admin.site.register(CategoriaTecnica)
admin.site.register(VariableTecnica)