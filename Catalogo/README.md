# 📦 Catálogo Dinámico por Categorías

Este directorio contiene el catálogo dinámico de productos de Gang Lian organizado por categorías. Los productos se cargan automáticamente desde la estructura jerárquica.

## 📁 Estructura Jerárquica

```
Catalogo/
├── CONSOLA_ALTURA_FIJA/              (Categoría 1)
│   ├── categoria.txt                 (Descripción de categoría)
│   ├── P001-MODELO_BASICO/           (Producto 1)
│   │   ├── descripcion.txt
│   │   ├── imagen1.jpg (opcional)
│   │   └── ...
│   └── P002-MODELO_PREMIUM/          (Producto 2)
│       ├── descripcion.txt
│       ├── imagen1.jpg (opcional)
│       └── ...
│
├── CONSOLA_ELEVACION_INTELIGENTE/    (Categoría 2)
│   ├── categoria.txt
│   ├── P101-DOBLE_MOTOR/
│   │   ├── descripcion.txt
│   │   └── ...
│   └── P102-TRIPLE_MOTOR/
│       ├── descripcion.txt
│       └── ...
│
└── MESA_REUNIONES/                   (Categoría 3)
    ├── categoria.txt
    ├── P201-VIDRIO_NEGRO/
    │   ├── descripcion.txt
    │   └── ...
    └── P202-MADERA_ROBLE/
        ├── descripcion.txt
        └── ...
```

## 🎯 Naming Convention

### Carpetas de Categoría
```
[NOMBRE_CATEGORIA]

Ejemplos:
- CONSOLA_ALTURA_FIJA
- CONSOLA_ELEVACION_INTELIGENTE
- MESA_REUNIONES
```

**Reglas:**
- Nombres en mayúsculas con guiones bajos (_)
- Se convierte automáticamente a: "CONSOLA ALTURA FIJA"
- Debe contener un archivo `categoria.txt`

### Carpetas de Producto
```
[ID]-[NOMBRE_PRODUCTO]

Ejemplos:
- P001-MODELO_BASICO
- P101-DOBLE_MOTOR
- P202-MADERA_ROBLE
```

**Reglas:**
- **ID:** P001, P101, P201, etc. (formato P### o P##)
- **NOMBRE:** Separado con guiones bajos (_), sin espacios
- Se convierte automáticamente a: "MODELO BASICO"

## 📝 Archivos por Nivel

### Archivo de Categoría: `categoria.txt`

Ubicación: `/Catalogo/[CATEGORIA]/categoria.txt`

**Contenido:**
```
CATEGORÍA: [NOMBRE]

Descripción:
[Texto descriptivo de la categoría]

Productos en esta categoría:
- [ID]-[NOMBRE]: Descripción breve
- [ID]-[NOMBRE]: Descripción breve

Uso recomendado:
- Uso 1
- Uso 2

Ventajas:
- Ventaja 1
- Ventaja 2
```

### Archivo de Producto: `descripcion.txt`

Ubicación: `/Catalogo/[CATEGORIA]/[PRODUCTO]/descripcion.txt`

**Formato sugerido:**
```
[NOMBRE DEL PRODUCTO]

Descripción:
[Texto descriptivo general]

Características principales:
- Punto 1
- Punto 2
- Punto 3

Especificaciones técnicas:
- Especificación 1
- Especificación 2

[Secciones adicionales según sea necesario]
```

## 🖼️ Imágenes

**Ubicación:** 
```
/Catalogo/[CATEGORIA]/[PRODUCTO]/imagen1.jpg
/Catalogo/[CATEGORIA]/[PRODUCTO]/imagen2.jpg
```

**Especificaciones:**
- Formatos: JPG, JPEG, PNG, WEBP
- Resolución mínima: 1200x800px
- Tamaño máximo: 2MB por imagen
- Nombre: `imagen1.jpg`, `imagen2.jpg`, etc.

**Nota:** La primera imagen encontrada será la portada en la galería.

## ➕ Agregar Nueva Categoría

### Paso 1: Crear la carpeta de categoría
```
Catalogo/MI_NUEVA_CATEGORIA/
```

### Paso 2: Crear archivo de categoría
Crear `/Catalogo/MI_NUEVA_CATEGORIA/categoria.txt`

### Paso 3: Crear carpetas de productos
```
Catalogo/MI_NUEVA_CATEGORIA/P001-PRODUCTO_1/
Catalogo/MI_NUEVA_CATEGORIA/P002-PRODUCTO_2/
```

### Paso 4: Crear archivos de producto
Para cada producto, crear `/Catalogo/[CATEGORIA]/[PRODUCTO]/descripcion.txt`

### Paso 5: Agregar imágenes (opcional)
Colocar imágenes en `/Catalogo/[CATEGORIA]/[PRODUCTO]/`

### Paso 6: ¡Listo!
El sistema las carga automáticamente en la siguiente solicitud.

## ➕ Agregar Nuevo Producto a Categoría Existente

### Paso 1: Crear carpeta del producto
```
Catalogo/CONSOLA_ALTURA_FIJA/P003-NUEVO_MODELO/
```

### Paso 2: Crear descripción
Crear `descripcion.txt` con los detalles del producto

### Paso 3: Agregar imágenes
Colocar `imagen1.jpg`, `imagen2.jpg`, etc.

### Paso 4: ¡Listo!

## 🔄 Cómo Funciona el Sistema

1. **Flask lee el directorio `Catalogo/`** al cargar la página
2. **Para cada carpeta de categoría:**
   - Extrae el nombre (guiones bajos → espacios)
   - Lee `categoria.txt`
   - Busca subcarpetas de productos

3. **Para cada carpeta de producto:**
   - Extrae ID y nombre
   - Lee `descripcion.txt`
   - Busca la primera imagen disponible

4. **Los datos se estructuran jerárquicamente:**
   ```python
   {
       "CONSOLA ALTURA FIJA": {
           "description": "...",
           "products": [
               {"id": "P001", "name": "MODELO BASICO", ...},
               {"id": "P002", "name": "MODELO PREMIUM", ...}
           ]
       }
   }
   ```

5. **En la página web:**
   - Se muestran secciones por categoría
   - Cada categoría tiene sus productos
   - Cada producto tiene su página de detalle

## 📱 URLs de Acceso

**Página principal:**
```
http://localhost:5000/
```

**Productos individuales:**
```
http://localhost:5000/producto/P001 (Consola Altura Fija - Modelo Básico)
http://localhost:5000/producto/P002 (Consola Altura Fija - Modelo Premium)
http://localhost:5000/producto/P101 (Consola Elevación - Doble Motor)
http://localhost:5000/producto/P102 (Consola Elevación - Triple Motor)
http://localhost:5000/producto/P201 (Mesa Reuniones - Vidrio Negro)
http://localhost:5000/producto/P202 (Mesa Reuniones - Madera Roble)
```

## ✨ Características

✅ **Estructura jerárquica:** Categorías > Productos
✅ **Auto-descubrimiento:** Busca todas las carpetas automáticamente
✅ **Sin cambios en código:** Agrega productos sin tocar app.py
✅ **Escalable:** Sin límite de categorías y productos
✅ **Responsivo:** Funciona en móvil, tablet y desktop
✅ **SEO-friendly:** URLs limpias y títulos descriptivos

## 📋 Productos Incluidos

### CONSOLA ALTURA FIJA
- **P001:** MODELO BASICO
- **P002:** MODELO PREMIUM

### CONSOLA ELEVACION INTELIGENTE
- **P101:** DOBLE MOTOR
- **P102:** TRIPLE MOTOR (Profesional)

### MESA REUNIONES
- **P201:** VIDRIO NEGRO
- **P202:** MADERA ROBLE

## 📌 Notas Importantes

- **Sin límite:** Agrega todas las categorías y productos que necesites
- **IDs únicos:** Usa IDs diferentes (P001, P002, P101, etc.)
- **Orden:** Se muestran en orden alfabético
- **Sin espacios en carpetas:** Usa guiones bajos (_)
- **Encoding UTF-8:** Los archivos `.txt` deben estar en UTF-8
- **Categoría.txt requerido:** Cada categoría debe tener este archivo

## 🎁 Bonus Features

- **Breadcrumbs:** Navegación clara: Inicio > Catálogo > Categoría > Producto
- **Volver al catálogo:** Link para regresar
- **WhatsApp directo:** Desde cada producto
- **Header sticky:** Se queda arriba al scroll
- **Efecto hover:** Animaciones suaves
- **Descripciones completas:** Renderizado dinámico

## 🚀 Próximas Mejoras

- [ ] Galería de múltiples imágenes por producto
- [ ] Filtros dinámicos por categoría
- [ ] Especificaciones en formato JSON
- [ ] Comparador de productos
- [ ] Descargas de PDF con especificaciones
- [ ] Búsqueda cross-categorías
- [ ] Carrito de cotización

---

**Última actualización:** Diciembre 2026
**Versión:** 2.0 - Estructura Jerárquica
