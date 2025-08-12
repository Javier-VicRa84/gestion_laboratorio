@echo off
echo Activando entorno virtual...
call .venv\Scripts\activate.bat

echo Instalando dependencias...
pip install django pillow qrcode[pil] reportlab waitress python-decouple

echo Iniciando servidor de desarrollo...
python run_dev.py

pause