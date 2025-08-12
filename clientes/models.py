from django.db import models
from django.utils import timezone

class Cliente(models.Model):
    OPCIONES_TIPO = [
        ('empresa', 'Empresa'),
        ('persona', 'Persona Física'),
    ]
    
    tipo = models.CharField(max_length=10, choices=OPCIONES_TIPO, default='empresa')
    razon_social = models.CharField(max_length=200, verbose_name="Razón Social / Nombre completo")
    cuit_dni = models.CharField(max_length=20, unique=True, verbose_name="CUIT / DNI")
    direccion = models.CharField(max_length=200)
    localidad = models.CharField(max_length=100)
    provincia = models.CharField(max_length=100)
    telefono = models.CharField(max_length=20, blank=True, null=True)
    email = models.EmailField(blank=True, null=True)
    persona_contacto = models.CharField(max_length=100)
    observaciones = models.TextField(blank=True, null=True)
    fecha_alta = models.DateTimeField(auto_now_add=True)
    fecha_ultima_modificacion = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "Cliente"
        verbose_name_plural = "Clientes"
        ordering = ['razon_social']
    
    def __str__(self):
        return f"{self.razon_social} ({self.cuit_dni})"
    
    @property
    def total_muestras(self):
        return self.muestras.count()
    
    @property
    def ultimo_analisis(self):
        ultima_muestra = self.muestras.order_by('-fecha_ingreso').first()
        return ultima_muestra.fecha_ingreso if ultima_muestra else None


class ContactoTecnico(models.Model):
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE, related_name='contactos')
    nombre_completo = models.CharField(max_length=100)
    cargo = models.CharField(max_length=50, blank=True, null=True)
    telefono = models.CharField(max_length=20, blank=True, null=True)
    celular = models.CharField(max_length=20, blank=True, null=True)  # Nuevo campo
    email = models.EmailField()
    es_principal = models.BooleanField(default=False)
    
    class Meta:
        verbose_name = "Contacto Técnico"
        verbose_name_plural = "Contactos Técnicos"
        ordering = ['-es_principal', 'nombre_completo']
    
    def __str__(self):
        return f"{self.nombre_completo} - {self.cliente.razon_social}"