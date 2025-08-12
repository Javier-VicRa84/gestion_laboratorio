import os
import sys

# Añadir el directorio del proyecto al PATH
project_root = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, project_root)

# Verificar que estamos en el entorno virtual
if hasattr(sys, 'real_prefix') or (hasattr(sys, 'base_prefix') and sys.base_prefix != sys.prefix):
    print("✓ Entorno virtual activado correctamente")
else:
    print("⚠ Advertencia: No se detecta un entorno virtual activado")

try:
    from django.core.management import execute_from_command_line
    print("✓ Django importado correctamente")
except ImportError as e:
    print(f"✗ Error importando Django: {e}")
    print("Por favor, activa el entorno virtual con: .venv\\Scripts\\activate")
    sys.exit(1)

if __name__ == '__main__':
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')
    execute_from_command_line(['manage.py', 'runserver'])