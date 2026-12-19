"""
WSGI configuration para PythonAnywhere.
Este archivo es necesario para que PythonAnywhere pueda servir la aplicación Flask.
"""
import sys
from pathlib import Path

# Agregar el directorio del proyecto al path de Python
project_dir = Path(__file__).parent.absolute()
sys.path.insert(0, str(project_dir))

from app import app

# PythonAnywhere busca una variable llamada 'application'
application = app

if __name__ == "__main__":
    app.run()
