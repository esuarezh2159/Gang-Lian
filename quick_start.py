#!/usr/bin/env python
"""
Quick Start Script para Gang Lian Web
Instala dependencias y ejecuta el servidor en un comando
"""

import os
import sys
import subprocess
import webbrowser
import time
from pathlib import Path

def print_header():
    print("\n" + "="*60)
    print("🏢 GANG LIAN - MINING GROUP SAC")
    print("   Sitio Web Profesional")
    print("="*60 + "\n")

def check_python():
    """Verifica que Python 3.8+ esté instalado"""
    if sys.version_info < (3, 8):
        print("❌ Error: Se requiere Python 3.8 o superior")
        print(f"   Versión actual: {sys.version}")
        sys.exit(1)
    print(f"✅ Python {sys.version.split()[0]} detectado")

def check_requirements():
    """Verifica si las dependencias están instaladas"""
    try:
        import flask
        print("✅ Flask está instalado")
        return True
    except ImportError:
        return False

def install_requirements():
    """Instala las dependencias necesarias"""
    print("\n📦 Instalando dependencias...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-q", "-r", "requirements.txt"])
        print("✅ Dependencias instaladas exitosamente")
    except subprocess.CalledProcessError:
        print("❌ Error al instalar dependencias")
        sys.exit(1)

def check_project_structure():
    """Verifica la estructura del proyecto"""
    print("\n📂 Verificando estructura del proyecto...")
    
    required = {
        'app.py': 'Aplicación principal',
        'templates/index.html': 'Plantilla HTML',
        'static/styles.css': 'Estilos CSS',
        'static/script.js': 'JavaScript',
    }
    
    all_good = True
    for file_path, description in required.items():
        if Path(file_path).exists():
            print(f"   ✅ {description}: {file_path}")
        else:
            print(f"   ⚠️  Falta: {description}: {file_path}")
            all_good = False
    
    # Verificar logo
    if Path('static/logo.png').exists():
        print(f"   ✅ Logo: static/logo.png")
    else:
        print(f"   ⚠️  IMPORTANTE: Coloca tu logo en: static/logo.png")
    
    return all_good

def start_server():
    """Inicia el servidor Flask"""
    print("\n🚀 Iniciando servidor...")
    print("-" * 60)
    
    try:
        # Importar y ejecutar la app
        from app import app
        
        # Dar un momento antes de abrir el navegador
        print("\n✅ Servidor iniciado exitosamente!\n")
        print("📍 Accede a: http://localhost:5000\n")
        print("💡 Presiona Ctrl+C para detener el servidor\n")
        print("-" * 60 + "\n")
        
        # Intentar abrir en el navegador (opcional)
        try:
            time.sleep(2)
            webbrowser.open('http://localhost:5000', new=2)
            print("🌐 Navegador abierto automáticamente\n")
        except:
            pass
        
        # Ejecutar servidor
        app.run(debug=True, host='0.0.0.0', port=5000)
        
    except Exception as e:
        print(f"❌ Error al iniciar el servidor: {e}")
        sys.exit(1)

def main():
    print_header()
    
    # Verificar Python
    check_python()
    
    # Verificar estructura
    check_project_structure()
    
    # Verificar/instalar requisitos
    if not check_requirements():
        install_requirements()
    else:
        print("✅ Todas las dependencias están instaladas")
    
    # Iniciar servidor
    try:
        start_server()
    except KeyboardInterrupt:
        print("\n\n⛔ Servidor detenido")
        print("👋 ¡Hasta luego!\n")
        sys.exit(0)

if __name__ == '__main__':
    main()
