# Script PowerShell para ejecutar Gang Lian Web
# Uso: .\run.ps1

Write-Host "=====================================" -ForegroundColor Cyan
Write-Host "GANG LIAN - MINING GROUP SAC" -ForegroundColor Cyan
Write-Host "Iniciando Servidor Web..." -ForegroundColor Cyan
Write-Host "=====================================" -ForegroundColor Cyan
Write-Host ""

# Verificar si Python está instalado
try {
    $pythonVersion = python --version 2>&1
    Write-Host "✅ $pythonVersion" -ForegroundColor Green
} catch {
    Write-Host "❌ Python no está instalado o no está en PATH" -ForegroundColor Red
    Write-Host "   Descárgalo desde: https://www.python.org/" -ForegroundColor Yellow
    pause
    exit
}

# Verificar/instalar dependencias
Write-Host ""
Write-Host "📦 Verificando dependencias..." -ForegroundColor Yellow

try {
    python -c "import flask" 2>$null
    Write-Host "✅ Flask está instalado" -ForegroundColor Green
} catch {
    Write-Host "⚠️  Instalando dependencias..." -ForegroundColor Yellow
    pip install -r requirements.txt | Out-Null
    Write-Host "✅ Dependencias instaladas" -ForegroundColor Green
}

Write-Host ""
Write-Host "=====================================" -ForegroundColor Cyan
Write-Host "🚀 Iniciando servidor..." -ForegroundColor Green
Write-Host "=====================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "📍 Accede a: http://localhost:5000" -ForegroundColor Yellow
Write-Host "💡 Presiona Ctrl+C para detener" -ForegroundColor Yellow
Write-Host ""

# Ejecutar la aplicación
python app.py

# Si se cierra
Write-Host ""
Write-Host "👋 Servidor detenido" -ForegroundColor Cyan
pause
