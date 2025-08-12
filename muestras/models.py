from django.db import models
from clientes.models import Cliente
from django.conf import settings
from django.utils import timezone

class Muestra(models.Model):
    ESTADOS = [
        ('pendiente', 'Pendiente'),
        ('procesando', 'En Proceso'),
        ('terminado', 'Terminado'),
        ('validado', 'Validado'),
    ]
    
    TIPOS_MUESTRA = [
        ('agua', 'Agua'),
        ('alimento', 'Alimento'),
        ('suelo', 'Suelo'),
        ('superficie', 'Superficie'),
        ('otro', 'Otro'),
    ]
    
    codigo = models.CharField(max_length=20, unique=True, verbose_name="Código de muestra")
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE, related_name='muestras')
    tipo = models.CharField(max_length=20, choices=TIPOS_MUESTRA)
    descripcion = models.TextField()
    fecha_ingreso = models.DateTimeField(auto_now_add=True)
    fecha_estimada_entrega = models.DateField()
    responsable_tecnico = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT)
    estado = models.CharField(max_length=15, choices=ESTADOS, default='pendiente')
    observaciones = models.TextField(blank=True)
    
    class Meta:
        verbose_name = "Muestra"
        verbose_name_plural = "Muestras"
        ordering = ['-fecha_ingreso']
    
    def __str__(self):
        return self.codigo
    
    def save(self, *args, **kwargs):
        if not self.codigo:
            last_code = Muestra.objects.order_by('-id').first()
            if last_code:
                last_number = int(last_code.codigo[3:])
            else:
                last_number = 0
            self.codigo = f"MUE{last_number+1:06d}"
        super().save(*args, **kwargs)

class AnalisisSolicitado(models.Model):
    muestra = models.ForeignKey(Muestra, on_delete=models.CASCADE, related_name='analisis_solicitados')
    tecnica = models.ForeignKey('tecnicas.TecnicaAnalitica', on_delete=models.PROTECT)
    
    class Meta:
        verbose_name = "Análisis Solicitado"
        verbose_name_plural = "Análisis Solicitados"
        unique_together = ('muestra', 'tecnica')
    
    def __str__(self):
        return f"{self.muestra.codigo} - {self.tecnica.nombre_parametro}"