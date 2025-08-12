import os
from waitress import serve
from core.wsgi import application

if __name__ == '__main__':
    # Configurar variables de entorno para producción
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')
    
    # Recolectar archivos estáticos
    os.system('python manage.py collectstatic --noinput')
    
    # Iniciar servidor con Waitress
    serve(application, host='0.0.0.0', port=8000)