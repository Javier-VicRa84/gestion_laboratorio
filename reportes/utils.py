import qrcode
from io import BytesIO
from django.core.files.base import ContentFile
from django.conf import settings
import os

def generar_qr_code(data, size=10, border=4):
    """
    Genera un código QR y lo guarda en media/qr_codes/
    Retorna la ruta del archivo generado
    """
    # Crear directorio si no existe
    qr_dir = os.path.join(settings.MEDIA_ROOT, 'qr_codes')
    os.makedirs(qr_dir, exist_ok=True)
    
    # Generar QR
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_L,
        box_size=size,
        border=border,
    )
    qr.add_data(data)
    qr.make(fit=True)
    
    img = qr.make_image(fill_color="black", back_color="white")
    
    # Guardar en memoria
    buffer = BytesIO()
    img.save(buffer, format="PNG")
    
    # Generar nombre de archivo único
    import uuid
    filename = f"qr_{uuid.uuid4().hex}.png"
    filepath = os.path.join(qr_dir, filename)
    
    # Guardar en disco
    with open(filepath, 'wb') as f:
        f.write(buffer.getvalue())
    
    # Retornar ruta relativa
    return os.path.join('qr_codes', filename)