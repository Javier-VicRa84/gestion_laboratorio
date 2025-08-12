from django.db import models
from django.utils import timezone

class Documento(models.Model):
    TIPOS_DOCUMENTO = [
        ('procedimiento', 'Procedimiento'),
        ('instructivo', 'Instructivo'),
        ('protocolo', 'Protocolo'),
        ('hoja_seguridad', 'Hoja de Seguridad'),
        ('manual', 'Manual'),
        ('formato', 'Formato'),
        ('otro', 'Otro'),
    ]
    
    ESTADOS = [
        ('vigente', 'Vigente'),
        ('revision', 'En Revisión'),
        ('obsoleto', 'Obsoleto'),
    ]
    
    titulo = models.CharField(max_length=200)
    tipo = models.CharField(max_length=20, choices=TIPOS_DOCUMENTO)
    codigo = models.CharField(max_length=50, blank=True, null=True)
    version = models.CharField(max_length=10, default="1.0")
    archivo = models.FileField(upload_to='documentacion/')
    fecha_publicacion = models.DateField(default=timezone.now)
    autor = models.CharField(max_length=100)
    revisor = models.CharField(max_length=100, blank=True, null=True)
    palabras_clave = models.CharField(max_length=200, blank=True)
    estado = models.CharField(max_length=20, choices=ESTADOS, default='vigente')
    resumen = models.TextField(blank=True)
    fecha_proxima_revision = models.DateField(blank=True, null=True)
    
    class Meta:
        verbose_name = "Documento"
        verbose_name_plural = "Documentos"
        ordering = ['-fecha_publicacion']
    
    def __str__(self):
        return f"{self.titulo} (v{self.version})"
    
    @property
    def nombre_archivo(self):
        return self.archivo.name.split('/')[-1]

class RevisionDocumento(models.Model):
    documento = models.ForeignKey(Documento, on_delete=models.CASCADE, related_name='revisiones')
    version = models.CharField(max_length=10)
    fecha = models.DateField(default=timezone.now)
    autor = models.CharField(max_length=100)
    cambios = models.TextField()
    archivo = models.FileField(upload_to='documentacion/revisiones/')
    
    class Meta:
        verbose_name = "Revisión de Documento"
        verbose_name_plural = "Revisiones de Documentos"
        ordering = ['-fecha']
    
    def __str__(self):
        return f"{self.documento.titulo} - v{self.version}"