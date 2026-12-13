# 🚀 Guía de Despliegue en PythonAnywhere

## Paso 1: Preparar la Cuenta en PythonAnywhere

1. Ve a [www.pythonanywhere.com](https://www.pythonanywhere.com)
2. Crea una cuenta o inicia sesión
3. Accede al Dashboard

---

## Paso 2: Clonar el Repositorio en PythonAnywhere

### En la Consola Bash de PythonAnywhere:

```bash
# Ir al directorio home
cd ~

# Clonar el repositorio
git clone https://github.com/esuarezh2159/Gang-Lian.git

# Entrar al directorio del proyecto
cd Gang-Lian

# Instalar las dependencias
pip install -r requirements.txt
```

---

## Paso 3: Crear la Aplicación Web

1. Ve a la sección **Web** en PythonAnywhere
2. Haz clic en **Add a new web app**
3. Selecciona **Manual configuration**
4. Elige **Python 3.10** (o la versión disponible)
5. Se creará un archivo WSGI por defecto

---

## Paso 4: Configurar el Archivo WSGI

1. En la sección **Web**, busca **WSGI configuration file**
2. Haz clic en el archivo (típicamente `/var/www/tunombre_pythonanywhere_com_wsgi.py`)
3. Reemplaza el contenido con:

```python
# WSGI entry point for PythonAnywhere
import sys
import os

# Añadir la ruta del proyecto al path de Python
path = '/home/TUNOMBRE/Gang-Lian'
if path not in sys.path:
    sys.path.append(path)

# Importar la aplicación Flask
from app import app

# La aplicación WSGI
application = app
```

> ⚠️ Reemplaza `TUNOMBRE` con tu nombre de usuario en PythonAnywhere

4. Guarda el archivo

---

## Paso 5: Configurar las Variables de Entorno

### Opción A: Archivo .env (Recomendado)

1. En la consola Bash:
```bash
cd ~/Gang-Lian
# Editar el archivo .env
nano .env
```

2. Actualiza los valores según tus necesidades:
   - `SECRET_KEY`: Genera una clave aleatoria
   - `MAIL_USERNAME` y `MAIL_PASSWORD`: Tus credenciales (opcional)

3. Guarda el archivo (Ctrl + O, Enter, Ctrl + X)

### Opción B: Variables de Entorno en PythonAnywhere

1. En la sección **Web**, busca **Environment variables**
2. Agrega:
   - `FLASK_ENV`: `production`
   - `DEBUG`: `False`
   - `SECRET_KEY`: Una clave aleatoria

---

## Paso 6: Configurar el Virtualenv

1. En la sección **Web**, busca **Virtualenv**
2. Si no hay virtualenv, crea uno:
   ```bash
   mkvirtualenv --python=/usr/bin/python3.10 ganglian
   ```

3. Luego instala las dependencias:
   ```bash
   pip install -r ~/Gang-Lian/requirements.txt
   ```

---

## Paso 7: Recargar la Aplicación Web

1. En la sección **Web**, busca el botón **Reload**
2. Haz clic para recargar la aplicación
3. Espera unos segundos

---

## Paso 8: Acceder a tu Aplicación

Tu aplicación estará disponible en:
```
https://TUNOMBRE.pythonanywhere.com
```

> Reemplaza `TUNOMBRE` con tu nombre de usuario en PythonAnywhere

---

## ✅ Verificación

Accede a tu URL y verifica que:
- ✓ La página carga correctamente
- ✓ La navegación funciona
- ✓ El formulario de contacto se muestra
- ✓ Los estilos CSS están aplicados
- ✓ Las imágenes se cargan

---

## 🔧 Troubleshooting

### Error: "ModuleNotFoundError: No module named 'app'"

**Solución**: Verifica que la ruta en `wsgi.py` sea correcta:
```python
path = '/home/TUNOMBRE/Gang-Lian'
```

### Error: "Template not found"

**Solución**: Asegúrate de que los archivos están en la carpeta `templates/`

### Error: "Static files not loading"

**Solución**: 
1. Ve a **Static files** en la sección Web
2. Mapea `/static/` a `/home/TUNOMBRE/Gang-Lian/static`

### La página se ve sin estilos

**Solución**: Recarga la página en el navegador (Ctrl + F5 o Cmd + Shift + R)

---

## 📝 Configuración de Base de Datos (Futuro)

Para agregar una base de datos en el futuro:

1. Ve a la sección **Databases**
2. Crea una base de datos MySQL o PostgreSQL
3. Actualiza el archivo `app.py` con las credenciales

---

## 🔐 Seguridad

### Cambiar la SECRET_KEY

```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

Copia el resultado y actualiza tu `.env` o variable de entorno.

### Desactivar Debug

Asegúrate de que en `app.py`:
```python
app.run(debug=False)  # Cambiar a False en producción
```

---

## 📚 Recursos Útiles

- [Documentación de PythonAnywhere](https://help.pythonanywhere.com/)
- [Documentación de Flask](https://flask.palletsprojects.com/)
- [Guía de Seguridad en Flask](https://flask.palletsprojects.com/en/2.3.x/security/)

---

## 💡 Próximas Mejoras

Después del despliegue inicial:

1. **Agregaciones de HTTPS**: PythonAnywhere lo proporciona automáticamente
2. **Emails**: Configurar SMTP para formulario de contacto
3. **Base de Datos**: Agregar SQLAlchemy para datos dinámicos
4. **Monitoreo**: Configurar logs y alertas

---

**Versión**: 1.0.0  
**Fecha**: Diciembre 2024  
**Estado**: Listo para despliegue

