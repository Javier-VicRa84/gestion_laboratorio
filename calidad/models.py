from django.db import models
from django.utils import timezone

class Equipo(models.Model):
    TIPOS_EQUIPO = [
        ('balanza', 'Balanza'),
        ('estufa', 'Estufa'),
        ('termometro', 'Termómetro'),
        ('phmetro', 'pHmetro'),
        ('espectrofotometro', 'Espectrofotómetro'),
        ('centrifuga', 'Centrífuga'),
        ('autoclave', 'Autoclave'),
        ('microscopio', 'Microscopio'),
        ('otro', 'Otro'),
    ]
    
    ESTADOS = [
        ('activo', 'Activo'),
        ('mantenimiento', 'En Mantenimiento'),
        ('inactivo', 'Inactivo'),
        ('fuera_servicio', 'Fuera de Servicio'),
    ]
    
    nombre = models.CharField(max_length=100)
    codigo_interno = models.CharField(max_length=50, unique=True)
    tipo = models.CharField(max_length=20, choices=TIPOS_EQUIPO)
    numero_serie = models.CharField(max_length=100, blank=True, null=True)
    fecha_compra = models.DateField()
    ubicacion = models.CharField(max_length=100)
    estado = models.CharField(max_length=20, choices=ESTADOS, default='activo')
    observaciones = models.TextField(blank=True)
    
    class Meta:
        verbose_name = "Equipo"
        verbose_name_plural = "Equipos"
        ordering = ['nombre']
    
    def __str__(self):
        return f"{self.nombre} ({self.codigo_interno})"
    
    @property
    def ultima_calibracion(self):
        return self.calibraciones.order_by('-fecha').first()
    
    @property
    def proxima_calibracion(self):
        ultima = self.ultima_calibracion
        if ultima and ultima.proxima_fecha:
            return ultima.proxima_fecha
        return None

class Calibracion(models.Model):
    TIPOS = [
        ('calibracion', 'Calibración'),
        ('verificacion', 'Verificación'),
        ('mantenimiento', 'Mantenimiento Preventivo'),
        ('reparacion', 'Reparación'),
    ]
    
    equipo = models.ForeignKey(Equipo, on_delete=models.CASCADE, related_name='calibraciones')
    tipo = models.CharField(max_length=20, choices=TIPOS)
    fecha = models.DateField()
    proxima_fecha = models.DateField()
    tecnico = models.CharField(max_length=100)
    resultados = models.TextField()
    certificado = models.FileField(upload_to='calidad/certificados/', blank=True, null=True)
    observaciones = models.TextField(blank=True)
    
    class Meta:
        verbose_name = "Calibración"
        verbose_name_plural = "Calibraciones"
        ordering = ['-fecha']
    
    def __str__(self):
        return f"{self.equipo.nombre} - {self.get_tipo_display()} ({self.fecha})"

class Mantenimiento(models.Model):
    TIPOS = [
        ('preventivo', 'Preventivo'),
        ('correctivo', 'Correctivo'),
        ('limpieza', 'Limpieza'),
    ]
    
    equipo = models.ForeignKey(Equipo, on_delete=models.CASCADE, related_name='mantenimientos')
    tipo = models.CharField(max_length=20, choices=TIPOS)
    fecha = models.DateTimeField(auto_now_add=True)
    tecnico = models.CharField(max_length=100)
    descripcion = models.TextField()
    resultados = models.TextField(blank=True)
    costo = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    proximo_mantenimiento = models.DateField(blank=True, null=True)
    
    class Meta:
        verbose_name = "Mantenimiento"
        verbose_name_plural = "Mantenimientos"
        ordering = ['-fecha']
    
    def __str__(self):
        return f"{self.equipo.nombre} - {self.get_tipo_display()} ({self.fecha.strftime('%d/%m/%Y')})"