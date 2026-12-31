"""
WSGI configuration para PythonAnywhere.
Este archivo es necesario para que PythonAnywhere pueda servir la aplicación Flask.
"""
import sys
from pathlib import Path

# Agregar el directorio del proyecto al path de Python
project_dir = Path(__file__).parent.absolute()
sys.path.insert(0, str(project_dir))

from app import app, catalog_cache

# Limpiar caché al iniciar la aplicación (tanto en desarrollo como en producción)
print("[WSGI] 🧹 Clearing cache on application startup...")
catalog_cache.clear()
print("[WSGI] ✅ Cache cleared - application ready")

# PythonAnywhere busca una variable llamada 'application'
application = app

if __name__ == "__main__":
    app.run()
