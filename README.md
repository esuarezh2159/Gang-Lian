# Gang Lian - Mining Group SAC | Sitio Web

Sitio web profesional desarrollado con Flask para Gang Lian Mining Group SAC, una empresa líder en la industria minera peruana.

## 📋 Características

✨ Diseño moderno y responsivo
📱 Compatible con dispositivos móviles
🎨 Branding profesional con logo de la empresa
🔗 Navegación intuitiva
📧 Formulario de contacto funcional
🚀 Rendimiento optimizado
♿ Accesibilidad mejorada

## 🛠️ Tecnologías

- **Backend**: Python 3.8+ con Flask
- **Frontend**: HTML5, CSS3, JavaScript (Vanilla)
- **Templating**: Jinja2
- **Email**: Flask-Mail (opcional)

## 📁 Estructura del Proyecto

```
catalogo/
├── app.py                 # Aplicación principal Flask
├── requirements.txt       # Dependencias del proyecto
├── README.md             # Este archivo
├── templates/
│   └── index.html        # Plantilla HTML principal
└── static/
    ├── styles.css        # Estilos CSS
    ├── script.js         # JavaScript del cliente
    └── logo.png          # Logo de la empresa
```

## 🚀 Instalación y Ejecución

### 1. Requisitos Previos
- Python 3.8 o superior
- pip (gestor de paquetes de Python)

### 2. Instalación de Dependencias

```bash
pip install -r requirements.txt
```

### 3. Ejecutar la Aplicación

```bash
python app.py
```

La aplicación estará disponible en: `http://localhost:5000`

## 📝 Configuración

### Variables de Entorno (Opcional)

Para habilitar el envío de emails, edita la sección de configuración en `app.py`:

```python
app.config['MAIL_SERVER'] = 'smtp.gmail.com'
app.config['MAIL_PORT'] = 587
app.config['MAIL_USE_TLS'] = True
app.config['MAIL_USERNAME'] = 'tu_email@gmail.com'
app.config['MAIL_PASSWORD'] = 'tu_contraseña'
```

## 📄 Rutas Disponibles

| Ruta | Método | Descripción |
|------|--------|-------------|
| `/` | GET | Página principal |
| `/api/empresa` | GET | Información de la empresa (JSON) |
| `/api/servicios` | GET | Lista de servicios (JSON) |
| `/api/productos` | GET | Lista de productos (JSON) |
| `/api/contacto` | POST | Enviar mensaje de contacto |

## 🎨 Personalización

### Cambiar Colores
Modifica las variables CSS en `static/styles.css`:

```css
:root {
    --primary-color: #c41e3a;      /* Rojo principal */
    --secondary-color: #1a3a52;    /* Azul secundario */
    --accent-color: #f39c12;       /* Color de acento */
}
```

### Cambiar Información de la Empresa
Edita el diccionario `EMPRESA_INFO` en `app.py`:

```python
EMPRESA_INFO = {
    'nombre': 'Gang Lian',
    'subtitulo': 'Mining Group SAC',
    'email': 'info@ganglian.com.pe',
    # ... más información
}
```

### Agregar Logo
1. Coloca el archivo `logo.png` en la carpeta `static/`
2. El logo se mostrará automáticamente en la navegación y footer

## 🔧 Desarrollo

### Modo Debug
La aplicación se ejecuta en modo debug por defecto para desarrollo:

```python
app.run(debug=True, host='0.0.0.0', port=5000)
```

### Para Producción
Desactiva el modo debug:

```python
app.run(debug=False)
```

## 📱 Responsive Design

El sitio se adapta perfectamente a:
- 📱 Dispositivos móviles (320px+)
- 📱 Tablets (768px+)
- 💻 Desktops (1024px+)

## 🔐 Seguridad

- Validación de formularios en servidor
- Protección CSRF (implementar si es necesario)
- Sanitización de entrada de datos

## 🐛 Solución de Problemas

### Puerto 5000 en Uso
Si el puerto 5000 está en uso, cambia el puerto en `app.py`:

```python
app.run(debug=True, host='0.0.0.0', port=5001)
```

### Problemas con Rutas de Archivos Estáticos
Asegúrate de que la estructura de carpetas sea correcta:
- `templates/` para archivos HTML
- `static/` para CSS, JS e imágenes

## 📞 Contacto y Soporte

Para información adicional sobre la empresa:
- Email: info@ganglian.com.pe
- Teléfono: +51 (1) 2345-6789

## 📄 Licencia

Este proyecto está desarrollado específicamente para Gang Lian Mining Group SAC.

## 🤝 Contribuciones

Para cambios o mejoras, contacta al equipo de desarrollo.

---

**Versión**: 1.0.0  
**Última actualización**: Diciembre 2024
