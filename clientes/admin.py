from django.contrib import admin
from .models import Cliente, ContactoTecnico

@admin.register(Cliente)
class ClienteAdmin(admin.ModelAdmin):
    list_display = ('razon_social', 'cuit_dni', 'localidad', 'total_muestras', 'ultimo_analisis', 'fecha_alta')
    list_filter = ('localidad', 'provincia', 'tipo')
    search_fields = ('razon_social', 'cuit_dni', 'persona_contacto')
    date_hierarchy = 'fecha_alta'
    fieldsets = (
        ('Información Básica', {
            'fields': ('tipo', 'razon_social', 'cuit_dni', 'persona_contacto')
        }),
        ('Ubicación', {
            'fields': ('direccion', 'localidad', 'provincia')
        }),
        ('Contacto', {
            'fields': ('telefono', 'email')
        }),
        ('Observaciones', {
            'fields': ('observaciones',)
        }),
    )

@admin.register(ContactoTecnico)
class ContactoTecnicoAdmin(admin.ModelAdmin):
    list_display = ('nombre_completo', 'cliente', 'cargo', 'email', 'es_principal')
    list_filter = ('es_principal', 'cliente__provincia')
    search_fields = ('nombre_completo', 'cliente__razon_social', 'email')