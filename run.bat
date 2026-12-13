@echo off
echo ======================================
echo Gang Lian - Mining Group SAC
echo Iniciando Servidor Web...
echo ======================================
echo.

pip install -r requirements.txt

echo.
echo ======================================
echo El servidor se esta iniciando...
echo Accede a: http://localhost:5000
echo ======================================
echo.

python app.py

pause
