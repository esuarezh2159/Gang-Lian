# 🚀 Guía de Configuración - Gang Lian Web

## ✅ Pasos para Poner en Marcha

### 1. **Agregar el Logo**
- Coloca el archivo `logo.png` que te proporcioné en la carpeta:
  ```
  d:\Gang Lian\catalogo\static\logo.png
  ```

### 2. **Instalar Dependencias**
Abre PowerShell o CMD en la carpeta del proyecto y ejecuta:
```powershell
pip install -r requirements.txt
```

### 3. **Ejecutar la Aplicación**

**Opción A - Usar el archivo batch (Más fácil):**
```
Haz doble clic en: run.bat
```

**Opción B - Usar PowerShell:**
```powershell
python app.py
```

### 4. **Acceder al Sitio**
Una vez que ves el mensaje:
```
Running on http://127.0.0.1:5000
```

Abre tu navegador y ve a:
```
http://localhost:5000
```

---

## 📝 Personalización Rápida

### Cambiar Información de la Empresa
Abre `app.py` y modifica la sección `EMPRESA_INFO`:

```python
EMPRESA_INFO = {
    'nombre': 'Gang Lian',
    'subtitulo': 'Mining Group SAC',
    'descripcion': 'Líderes en la industria minera con más de 15 años de experiencia',
    'telefono': '+51 (1) 2345-6789',      # ← Cambiar
    'email': 'info@ganglian.com.pe',      # ← Cambiar
    'ubicacion': 'Lima, Perú',            # ← Cambiar
}
```

### Cambiar Colores
Abre `static/styles.css` y modifica las variables CSS:

```css
:root {
    --primary-color: #c41e3a;      /* Rojo (actual) */
    --secondary-color: #1a3a52;    /* Azul (actual) */
    --accent-color: #f39c12;       /* Naranja (actual) */
}
```

---

## 📂 Estructura del Proyecto

```
catalogo/
├── app.py                          # Archivo principal Python
├── config.py                       # Configuraciones
├── requirements.txt                # Dependencias
├── run.bat                         # Ejecutable Windows
├── README.md                       # Documentación completa
├── SETUP.md                        # Este archivo
├── templates/
│   └── index.html                  # Página HTML
└── static/
    ├── styles.css                  # Estilos
    ├── script.js                   # JavaScript
    └── logo.png                    # ← COLOCAR AQUÍ
```

---

## 🌐 Secciones del Sitio

✅ **Inicio** - Hero section llamativo
✅ **Nosotros** - Información de la empresa con estadísticas
✅ **Servicios** - 4 servicios principales
✅ **Productos** - Oro, Cobre, Plata y otros minerales
✅ **Contacto** - Formulario funcional
✅ **Footer** - Enlaces y redes sociales

---

## 🔗 API Endpoints

La aplicación tiene endpoints JSON disponibles:

| Ruta | Descripción |
|------|-------------|
| `GET /` | Página principal |
| `GET /api/empresa` | Datos de la empresa |
| `GET /api/servicios` | Lista de servicios |
| `GET /api/productos` | Lista de productos |
| `POST /api/contacto` | Enviar mensaje |

---

## ⚙️ Configuración Avanzada

### Habilitar Envío de Emails
En `app.py`, descomenta y configura:

```python
# app.config['MAIL_SERVER'] = 'smtp.gmail.com'
# app.config['MAIL_PORT'] = 587
# app.config['MAIL_USE_TLS'] = True
# app.config['MAIL_USERNAME'] = 'tu_email@gmail.com'
# app.config['MAIL_PASSWORD'] = 'tu_contraseña'
```

### Cambiar Puerto
En `app.py`, modifica la última línea:

```python
# Por defecto usa puerto 5000
app.run(debug=True, host='0.0.0.0', port=5000)  # ← Cambiar aquí
```

---

## 🆘 Solución de Problemas

### ❌ "Port 5000 is already in use"
Cambia el puerto en `app.py`:
```python
app.run(debug=True, host='0.0.0.0', port=5001)
```

### ❌ "No module named 'flask'"
Instala las dependencias:
```powershell
pip install -r requirements.txt
```

### ❌ El logo no aparece
Asegúrate de que `logo.png` está en `static/` y que el nombre sea exacto.

---

## 📱 Responsive

El sitio se ve perfectamente en:
- 📱 Móviles
- 📱 Tablets  
- 💻 Desktops

---

## 🎯 Próximas Mejoras (Opcional)

- [ ] Base de datos para clientes
- [ ] Dashboard administrativo
- [ ] Sistema de blog
- [ ] Galería de proyectos
- [ ] Integración con redes sociales
- [ ] Certificado SSL

---

**¡Listo para comenzar! 🚀**

Cualquier pregunta o problemas, revisa `README.md` para documentación completa.
