"""
Script auxiliar para configurar el sitio web de Gang Lian
Copia el logo a la carpeta static
"""
import os
import shutil
from pathlib import Path

def setup_project():
    """Configura la estructura del proyecto"""
    
    # Rutas
    project_root = Path(__file__).parent
    static_dir = project_root / 'static'
    templates_dir = project_root / 'templates'
    
    # Crear carpetas si no existen
    static_dir.mkdir(exist_ok=True)
    templates_dir.mkdir(exist_ok=True)
    
    print("✅ Estructura del proyecto verificada")
    print(f"   - Carpeta static: {static_dir}")
    print(f"   - Carpeta templates: {templates_dir}")
    
    # Verificar archivos necesarios
    required_files = {
        'static/styles.css': 'CSS',
        'static/script.js': 'JavaScript',
        'templates/index.html': 'HTML Template',
        'app.py': 'Flask App',
        'config.py': 'Config',
        'requirements.txt': 'Requirements'
    }
    
    print("\n📋 Verificando archivos necesarios:")
    for file_path, description in required_files.items():
        full_path = project_root / file_path
        status = "✅" if full_path.exists() else "❌"
        print(f"   {status} {description}: {file_path}")
    
    # Instrucciones para el logo
    print("\n🖼️  IMPORTANTE - Agregar Logo:")
    print("   1. Guarda tu logo como 'logo.png' en:")
    print(f"      {static_dir}\\logo.png")
    print("   2. El logo debe ser un archivo PNG")
    print("   3. Recomendación: 200x200px o más")
    
    print("\n🚀 Pasos para ejecutar:")
    print("   1. pip install -r requirements.txt")
    print("   2. python app.py")
    print("   3. Abre http://localhost:5000 en tu navegador")
    
    print("\n✨ ¡Configuración completada!")

if __name__ == '__main__':
    setup_project()
