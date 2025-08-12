from django.db import models
from muestras.models import Muestra
from tecnicas.models import TecnicaAnalitica
from django.conf import settings  # Importar settings

class ResultadoAnalisis(models.Model):
    ESTADOS = [
        ('pendiente', 'Pendiente'),
        ('procesando', 'Procesando'),
        ('validado', 'Validado'),
        ('rechazado', 'Rechazado'),
    ]
    
    muestra = models.ForeignKey(Muestra, on_delete=models.CASCADE)
    tecnica = models.ForeignKey(TecnicaAnalitica, on_delete=models.PROTECT)
    estado = models.CharField(max_length=10, choices=ESTADOS, default='pendiente')
    observaciones = models.TextField(blank=True)
    analista = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT)  # Cambiado aquí
    fecha_registro = models.DateTimeField(auto_now_add=True)
    fecha_validacion = models.DateTimeField(blank=True, null=True)
    
    class Meta:
        verbose_name = "Resultado de Análisis"
        verbose_name_plural = "Resultados de Análisis"
        unique_together = ('muestra', 'tecnica')
    
    def __str__(self):
        return f"{self.muestra.codigo} - {self.tecnica.nombre_parametro}"

class ValorVariable(models.Model):
    resultado = models.ForeignKey(ResultadoAnalisis, on_delete=models.CASCADE, related_name='valores')
    variable = models.CharField(max_length=50)  # Nombre de la variable
    valor = models.FloatField()
    
    class Meta:
        verbose_name = "Valor de Variable"
        verbose_name_plural = "Valores de Variables"
    
    def __str__(self):
        return f"{self.variable}: {self.valor}"