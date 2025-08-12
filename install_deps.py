import subprocess
import sys

def install(package):
    subprocess.check_call([sys.executable, "-m", "pip", "install", package])

# Instalar dependencias críticas
packages = [
    "Pillow==10.0.1",
    "qrcode[pil]==7.4.2",
    "reportlab==4.0.4",
    "waitress==2.1.2",
    "python-decouple==3.8"
]

for package in packages:
    try:
        print(f"Instalando {package}...")
        install(package)
        print(f"✓ {package} instalado correctamente")
    except subprocess.CalledProcessError as e:
        print(f"✗ Error instalando {package}: {e}")

print("Instalación completada")