from django.db import models
from django.core.validators import RegexValidator

class CategoriaTecnica(models.Model):
    nombre = models.CharField(max_length=100, unique=True)
    descripcion = models.TextField(blank=True)
    
    class Meta:
        verbose_name = "Categoría de Técnica"
        verbose_name_plural = "Categorías de Técnicas"
    
    def __str__(self):
        return self.nombre

class TecnicaAnalitica(models.Model):
    ESTADOS = [
        ('activa', 'Activa'),
        ('inactiva', 'Inactiva'),
    ]
    
    nombre_parametro = models.CharField(max_length=200)
    metodo = models.CharField(max_length=100)
    categoria = models.ForeignKey(CategoriaTecnica, on_delete=models.PROTECT)
    formula = models.TextField(
        help_text="Use {var1}, {var2} para variables",
        validators=[RegexValidator(r'^[\w\{\}\+\-\*\/\(\)\. ]+$', 'Fórmula inválida')]
    )
    estado = models.CharField(max_length=10, choices=ESTADOS, default='activa')
    fecha_ultima_edicion = models.DateTimeField(auto_now=True)
    referencias = models.TextField(blank=True)
    
    class Meta:
        verbose_name = "Técnica Analítica"
        verbose_name_plural = "Técnicas Analíticas"
    
    def __str__(self):
        return f"{self.nombre_parametro} ({self.metodo})"

class VariableTecnica(models.Model):
    TIPOS = [
        ('constante', 'Constante'),
        ('variable', 'Variable'),
    ]
    
    tecnica = models.ForeignKey(TecnicaAnalitica, on_delete=models.CASCADE, related_name='variables')
    nombre = models.CharField(max_length=50)
    unidad = models.CharField(max_length=20)
    tipo = models.CharField(max_length=10, choices=TIPOS)
    valor_defecto = models.FloatField(blank=True, null=True)
    
    class Meta:
        verbose_name = "Variable de Técnica"
        verbose_name_plural = "Variables de Técnicas"
        unique_together = ('tecnica', 'nombre')
    
    def __str__(self):
        return f"{self.nombre} ({self.unidad})"