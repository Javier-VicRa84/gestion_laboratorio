from django.db import models
from django.contrib.auth.models import AbstractUser

class Usuario(AbstractUser):
    ROLES = [
        ('admin', 'Administrador'),
        ('tecnico', 'Técnico'),
        ('analista', 'Analista'),
        ('cliente', 'Cliente'),
    ]
    
    rol = models.CharField(max_length=20, choices=ROLES, default='tecnico')
    telefono = models.CharField(max_length=20, blank=True, null=True)
    departamento = models.CharField(max_length=100, blank=True, null=True)
    
    class Meta:
        verbose_name = "Usuario"
        verbose_name_plural = "Usuarios"
    
    def __str__(self):
        return f"{self.username} ({self.rol})"
    
    # Al final del archivo, añade:
AUTH_USER_MODEL = 'usuarios.Usuario'