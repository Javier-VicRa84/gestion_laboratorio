import sys
import os

print("=== Verificación del Entorno ===")
print(f"Python ejecutable: {sys.executable}")
print(f"Versión de Python: {sys.version}")
print(f"Directorio actual: {os.getcwd()}")
print(f"PYTHONPATH: {sys.path}")

# Verificar Django
try:
    import django
    print(f"✓ Django instalado: {django.get_version()}")
except ImportError:
    print("✗ Django no está instalado")

# Verificar entorno virtual
if hasattr(sys, 'real_prefix') or (hasattr(sys, 'base_prefix') and sys.base_prefix != sys.prefix):
    print("✓ Entorno virtual activado")
else:
    print("✗ Entorno virtual no activado")

# Verificar dependencias
dependencies = ['pillow', 'qrcode', 'reportlab', 'waitress']
for dep in dependencies:
    try:
        __import__(dep)
        print(f"✓ {dep} instalado")
    except ImportError:
        print(f"✗ {dep} no instalado")