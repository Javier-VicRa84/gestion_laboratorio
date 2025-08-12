from django.db import models
from muestras.models import Muestra
from django.conf import settings

class Reporte(models.Model):
    muestra = models.ForeignKey(Muestra, on_delete=models.CASCADE)
    fecha_emision = models.DateTimeField(auto_now_add=True)
    responsable = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT)
    archivo_pdf = models.FileField(upload_to='reportes/', blank=True, null=True)
    qr_path = models.CharField(max_length=255, blank=True, null=True)
    
    class Meta:
        verbose_name = "Reporte"
        verbose_name_plural = "Reportes"
    
    def __str__(self):
        return f"Reporte {self.muestra.codigo} - {self.fecha_emision.strftime('%d/%m/%Y')}"
    
    @property
    def qr_url(self):
        if self.qr_path:
            return f"/media/{self.qr_path}"
        return None