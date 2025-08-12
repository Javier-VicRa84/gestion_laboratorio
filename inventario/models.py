# inventario/models.py
from django.db import models
from django.utils import timezone
from django.conf import settings

class Proveedor(models.Model):
    nombre = models.CharField(max_length=100)
    contacto = models.CharField(max_length=100, blank=True)
    telefono = models.CharField(max_length=20, blank=True)
    email = models.EmailField(blank=True)
    direccion = models.TextField(blank=True)
    
    class Meta:
        verbose_name = "Proveedor"
        verbose_name_plural = "Proveedores"
        ordering = ['nombre']
    
    def __str__(self):
        return self.nombre

class Insumo(models.Model):
    TIPOS_INSUMO = [
        ('reactivo', 'Reactivo'),
        ('material', 'Material de Laboratorio'),
        ('equipo_desechable', 'Equipo Desechable'),
        ('medio_cultivo', 'Medio de Cultivo'),
        ('patron', 'Patrón'),
        ('otro', 'Otro'),
    ]
    
    UNIDADES = [
        ('ml', 'Mililitros (ml)'),
        ('l', 'Litros (l)'),
        ('g', 'Gramos (g)'),
        ('kg', 'Kilogramos (kg)'),
        ('mg', 'Miligramos (mg)'),
        ('ul', 'Microlitros (µl)'),
        ('unidades', 'Unidades'),
        ('cajas', 'Cajas'),
        ('frascos', 'Frascos'),
    ]
    
    nombre_comercial = models.CharField(max_length=100)
    nombre_tecnico = models.CharField(max_length=100, blank=True)
    tipo = models.CharField(max_length=20, choices=TIPOS_INSUMO)
    proveedor = models.ForeignKey(Proveedor, on_delete=models.PROTECT)
    unidad = models.CharField(max_length=20, choices=UNIDADES)
    costo_unitario = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    codigo_interno = models.CharField(max_length=50, blank=True, null=True)
    observaciones = models.TextField(blank=True)
    
    class Meta:
        verbose_name = "Insumo"
        verbose_name_plural = "Insumos"
        ordering = ['nombre_comercial']
    
    def __str__(self):
        return self.nombre_comercial
    
    @property
    def stock_total(self):
        return sum(lote.cantidad for lote in self.lotes.all() if lote.cantidad > 0)

class Lote(models.Model):
    insumo = models.ForeignKey(Insumo, on_delete=models.CASCADE, related_name='lotes')
    numero_lote = models.CharField(max_length=50)
    fecha_ingreso = models.DateField(default=timezone.now)
    fecha_vencimiento = models.DateField()
    cantidad = models.DecimalField(max_digits=10, decimal_places=2)
    ubicacion = models.CharField(max_length=100)
    certificado = models.FileField(upload_to='inventario/certificados/', blank=True, null=True)
    observaciones = models.TextField(blank=True)
    
    class Meta:
        verbose_name = "Lote"
        verbose_name_plural = "Lotes"
        ordering = ['-fecha_ingreso']
        unique_together = ['insumo', 'numero_lote']
    
    def __str__(self):
        return f"{self.insumo.nombre_comercial} - Lote {self.numero_lote}"
    
    @property
    def esta_vencido(self):
        return self.fecha_vencimiento < timezone.now().date()
    
    @property
    def proximo_a_vencer(self):
        return (self.fecha_vencimiento - timezone.now().date()).days <= 30

class MovimientoInventario(models.Model):
    TIPOS_MOVIMIENTO = [
        ('entrada', 'Entrada'),
        ('salida', 'Salida'),
        ('ajuste', 'Ajuste'),
    ]
    
    lote = models.ForeignKey(Lote, on_delete=models.PROTECT, related_name='movimientos')
    tipo = models.CharField(max_length=10, choices=TIPOS_MOVIMIENTO)
    cantidad = models.DecimalField(max_digits=10, decimal_places=2)
    fecha = models.DateTimeField(auto_now_add=True)
    usuario = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT)  # Corregido aquí
    motivo = models.CharField(max_length=200)
    documento_referencia = models.CharField(max_length=50, blank=True)
    
    class Meta:
        verbose_name = "Movimiento de Inventario"
        verbose_name_plural = "Movimientos de Inventario"
        ordering = ['-fecha']
    
    def __str__(self):
        return f"{self.get_tipo_display()} - {self.lote.insumo.nombre_comercial} ({self.cantidad} {self.lote.insumo.unidad})"