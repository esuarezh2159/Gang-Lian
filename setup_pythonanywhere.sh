#!/bin/bash

# Script de Configuración Automática para PythonAnywhere
# Uso: bash setup_pythonanywhere.sh

echo "=========================================="
echo "🚀 Configurando Gang Lian en PythonAnywhere"
echo "=========================================="

# Variables
PROJECT_NAME="Gang-Lian"
VENV_NAME="ganglian"
GITHUB_REPO="https://github.com/esuarezh2159/Gang-Lian.git"
HOME_DIR="/home/GANGLIANMG"

echo ""
echo "📂 Paso 1: Clonar repositorio"
cd ~
if [ ! -d "$PROJECT_NAME" ]; then
    git clone $GITHUB_REPO
    echo "✅ Repositorio clonado"
else
    echo "⚠️  Repositorio ya existe"
fi

echo ""
echo "🐍 Paso 2: Crear/Activar virtualenv"
mkvirtualenv --python=/usr/bin/python3.10 $VENV_NAME 2>/dev/null
source ~/.virtualenvs/$VENV_NAME/bin/activate

echo ""
echo "📦 Paso 3: Instalar dependencias"
cd ~/$PROJECT_NAME
pip install -r requirements.txt
echo "✅ Dependencias instaladas"

echo ""
echo "🔑 Paso 4: Generar SECRET_KEY"
SECRET_KEY=$(python -c "import secrets; print(secrets.token_hex(32))")
echo "✅ SECRET_KEY generada: $SECRET_KEY"

echo ""
echo "⚙️  Paso 5: Configurar archivo .env"
cat > .env <<EOF
FLASK_ENV=production
DEBUG=False
SECRET_KEY=$SECRET_KEY
MAIL_SERVER=smtp.gmail.com
MAIL_PORT=587
MAIL_USE_TLS=True
MAIL_USERNAME=tu_email@gmail.com
MAIL_PASSWORD=tu_contraseña_de_aplicacion
EOF
echo "✅ Archivo .env creado"

echo ""
echo "=========================================="
echo "✨ Configuración completada"
echo "=========================================="
echo ""
echo "📝 Próximos pasos:"
echo "1. Ve a la sección 'Web' en PythonAnywhere"
echo "2. Busca 'WSGI configuration file'"
echo "3. Reemplaza el contenido con el que está en PYTHONWHERE_SETUP.md"
echo "4. Busca 'Static files' y configura:"
echo "   URL: /static/"
echo "   Directory: /home/GANGLIANMG/Gang-Lian/static"
echo "5. Haz clic en 'Reload' para reiniciar la aplicación"
echo ""
echo "🌐 Tu aplicación estará en:"
echo "https://GANGLIANMG.pythonanywhere.com"
echo ""
