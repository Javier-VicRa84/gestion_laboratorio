import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')
django.setup()

from clientes.models import Cliente, ContactoTecnico

# Crear cliente de prueba
cliente = Cliente.objects.create(
    tipo='empresa',
    razon_social='Laboratorios SA',
    cuit_dni='30-12345678-9',
    direccion='Av. Principal 123',
    localidad='Capital',
    provincia='Buenos Aires',
    telefono='11-1234-5678',
    email='contacto@lab.com',
    persona_contacto='Juan Pérez',
    observaciones='Cliente corporativo'
)

# Crear contacto técnico
ContactoTecnico.objects.create(
    cliente=cliente,
    nombre_completo='Ana García',
    cargo='Jefa de Laboratorio',
    telefono='11-9876-5432',
    email='ana.garcia@lab.com',
    es_principal=True
)

print(f"Cliente creado: {cliente}")
print(f"Total de muestras: {cliente.total_muestras}")
print(f"Último análisis: {cliente.ultimo_analisis}")