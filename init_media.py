# init_media.py
import os

# Directorios a crear
dirs = [
    'media',
    'media/qr_codes',
    'media/reportes'
]

for directory in dirs:
    os.makedirs(directory, exist_ok=True)
    print(f"Directorio creado: {directory}")

print("Directorios creados correctamente")