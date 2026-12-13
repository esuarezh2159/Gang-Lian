# WSGI entry point for PythonAnywhere
import sys
import os

# Añadir la ruta del proyecto al path de Python
path = '/home/GANGLIANMMC/Gang-Lian'
if path not in sys.path:
    sys.path.append(path)

# Importar la aplicación Flask
from app import app

# La aplicación WSGI
application = app
