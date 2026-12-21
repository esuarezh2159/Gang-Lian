import os
import time
from urllib.parse import quote
from pathlib import Path
from flask import Flask, render_template, request, send_file

# Configurar Flask para servir assets estáticos desde la carpeta 'static'
app = Flask(__name__, static_folder='static', static_url_path='/static')

# ===== SISTEMA DE CACHÉ =====
class CatalogCache:
    """Sistema de caché con TTL para el catálogo dinámico"""
    def __init__(self, ttl_seconds=300):
        self.ttl_seconds = ttl_seconds
        self.data = None
        self.timestamp = None
        self.catalog_path = None
        self.last_check = None
    
    def is_valid(self, catalog_path):
        """Verifica si el caché es válido"""
        # Si no hay datos, no es válido
        if self.data is None or self.timestamp is None:
            return False
        
        # Si pasó el TTL, no es válido
        if time.time() - self.timestamp > self.ttl_seconds:
            return False
        
        # Si la carpeta del catálogo cambió, no es válido
        if self.catalog_path != catalog_path:
            return False
        
        return True
    
    def get(self, catalog_path):
        """Obtiene datos del caché si es válido"""
        if self.is_valid(catalog_path):
            return self.data
        return None
    
    def set(self, data, catalog_path):
        """Almacena datos en el caché"""
        self.data = data
        self.timestamp = time.time()
        self.catalog_path = catalog_path
    
    def clear(self):
        """Limpia el caché"""
        self.data = None
        self.timestamp = None
        self.catalog_path = None

# Instancia global del caché
catalog_cache = CatalogCache(ttl_seconds=300)  # 5 minutos

# Ruta de test para diagnosticar carga de imágenes
@app.route('/test-images')
def test_images():
    """Página de test para verificar carga de imágenes hero"""
    with open(Path(__file__).parent / 'test_image_load.html', 'r', encoding='utf-8') as f:
        return f.read()

# Test directo para hero-3
@app.route('/debug/hero-3-direct')
def debug_hero3():
    """Test directo para cargar hero-3.jpg"""
    file_path = Path(__file__).parent / 'public' / 'hero-images' / 'hero-3.jpg'
    print(f"\n=== DIRECT HERO-3 TEST ===")
    print(f"Path: {file_path}")
    print(f"Exists: {file_path.exists()}")
    if file_path.exists():
        print(f"Size: {file_path.stat().st_size} bytes")
        # Read first 10 bytes
        with open(file_path, 'rb') as f:
            first_bytes = f.read(10)
            print(f"First bytes: {first_bytes.hex()}")
    print("=== END TEST ===\n")
    
    from flask import make_response, send_file
    if not file_path.exists():
        return "File not found", 404
    
    response = make_response(send_file(file_path, mimetype='image/jpeg'))
    response.headers['Cache-Control'] = 'no-cache, no-store, must-revalidate'
    response.headers['Content-Type'] = 'image/jpeg'
    response.headers['Content-Length'] = str(file_path.stat().st_size)
    return response

# Ruta de test para diagnosticar carga de imágenes
@app.route('/static/hero-images/<filename>')
def serve_hero_image(filename):
    """Sirve imágenes del carrusel hero desde public/hero-images"""
    from flask import send_file, make_response
    file_path = Path(__file__).parent / 'public' / 'hero-images' / filename
    
    # Log para debugging
    print(f"[HERO IMAGE] Requesting: {filename}")
    print(f"[HERO IMAGE] Full path: {file_path}")
    print(f"[HERO IMAGE] Exists: {file_path.exists()}")
    
    if not file_path.exists():
        print(f"[HERO IMAGE] ERROR: Archivo no encontrado - {filename}")
        return "Imagen no encontrada", 404
    
    # Detectar MIME type
    ext = file_path.suffix.lower()
    mime_types = {
        '.jpg': 'image/jpeg',
        '.jpeg': 'image/jpeg',
        '.png': 'image/png',
        '.gif': 'image/gif',
        '.webp': 'image/webp',
    }
    mime_type = mime_types.get(ext, 'image/jpeg')
    
    file_size = file_path.stat().st_size
    print(f"[HERO IMAGE] Serving: {filename} ({file_size} bytes, type: {mime_type})")
    
    response = make_response(send_file(file_path, mimetype=mime_type))
    
    # Agregar headers para evitar problemas de cache
    response.headers['Cache-Control'] = 'public, max-age=3600'
    response.headers['Pragma'] = 'cache'
    
    return response

# Ruta al catálogo
CATALOGO_PATH = Path(__file__).parent / 'Catalogo'

# Número de WhatsApp de la empresa
WHATSAPP_NUMBER = "+51974864315"

PRODUCTS = [
    {
        "name": "Plataforma elevadora inteligente GL-01",
        "category": "Plataformas",
        "description": "Convierte cualquier mesa en una estación de trabajo activa, cómoda y adaptable.",
        "image": "/static/no-image.svg",
        "label": "MÁS VENDIDO",
    },
    {
        "name": "Escritorio eléctrico Elevate Pro",
        "category": "Escritorios",
        "description": "Altura regulable con un movimiento. Diseñado para acompañar tu ritmo de trabajo.",
        "image": "/static/no-image.svg",
        "label": "ERGONOMÍA",
    },
    {
        "name": "Silla ergonómica Ergo Flex",
        "category": "Sillas",
        "description": "Soporte inteligente y comodidad duradera para largas jornadas de concentración.",
        "image": "/static/no-image.svg",
        "label": "CONFORT DIARIO",
    },
    {
        "name": "Estación ejecutiva Workstation",
        "category": "Oficina integral",
        "description": "Una solución completa para crear espacios profesionales, ordenados y productivos.",
        "image": "/static/no-image.svg",
        "label": "PROYECTOS",
    },
]

CATEGORIES = ["Todos", "Plataformas", "Escritorios", "Sillas", "Oficina integral"]


def load_catalog_data():
    """Carga dinámicamente todas las categorías y productos del catálogo con caché"""
    global catalog_cache
    
    # Intentar obtener del caché
    cached_data = catalog_cache.get(CATALOGO_PATH)
    if cached_data is not None:
        return cached_data
    
    # Si no está en caché, cargar desde el sistema de archivos
    categories = {}
    
    if not CATALOGO_PATH.exists():
        catalog_cache.set(categories, CATALOGO_PATH)
        return categories
    
    # Iterar sobre cada categoría (carpetas principales en Catalogo/)
    for category_folder in sorted(CATALOGO_PATH.iterdir()):
        if not category_folder.is_dir():
            continue
        
        category_name = category_folder.name.replace('_', ' ')
        
        # Leer descripción de la categoría (info.txt)
        category_info_file = category_folder / 'info.txt'
        category_desc = ""
        if category_info_file.exists():
            category_desc = category_info_file.read_text(encoding='utf-8')
        
        products = []
        
        # Iterar sobre cada producto dentro de la categoría
        for product_folder in sorted(category_folder.iterdir()):
            if not product_folder.is_dir() or product_folder.name.startswith('.'):
                continue
            
            # Obtener ID y nombre del producto
            folder_name = product_folder.name
            parts = folder_name.split('-', 1)
            if len(parts) < 2:
                continue
            
            product_id = parts[0]
            product_name = parts[1].replace('_', ' ')
            
            # Leer descripción del producto (info.txt)
            info_file = product_folder / 'info.txt'
            description = ""
            if info_file.exists():
                description = info_file.read_text(encoding='utf-8')
            
            # Buscar todas las imágenes del producto
            images = []
            for img_ext in ['jpg', 'jpeg', 'png', 'webp']:
                img_files = sorted(product_folder.glob(f'imagen*.{img_ext}'))
                for img_file in img_files:
                    image_url = f"/catalogo/{category_folder.name}/{folder_name}/{img_file.name}"
                    images.append(image_url)
            
            # Si no hay imágenes, usar imagen por defecto
            if not images:
                images = ["/static/no-image.svg"]
            
            # Primera imagen es la principal
            primary_image = images[0]
            
            products.append({
                "id": product_id,
                "name": product_name,
                "folder": folder_name,
                "category_folder": category_folder.name,
                "description": description,
                "image": primary_image,  # Primera imagen (thumbnail)
                "images": images,  # Todas las imágenes (para modal/galería)
                "label": "NUEVO",
            })
        
        if products:  # Solo agregar categoría si tiene productos
            categories[category_name] = {
                "description": category_desc,
                "products": products,
                "folder": category_folder.name
            }
    
    # Almacenar en caché
    catalog_cache.set(categories, CATALOGO_PATH)
    
    return categories


def whatsapp_url(product_name, product_description=""):
    """Genera URL de WhatsApp con mensaje mejorado del producto"""
    # Crear mensaje personalizado
    if product_description:
        # Extraer características del descripción
        description_text = product_description
        if 'Descripción:' in description_text:
            description_text = description_text.split('Descripción:')[1].split('Características')[0].strip()
        
        # Crear mensaje con características
        message = f"¡Hola! Me interesa este producto:\n\n📦 *{product_name}*\n\n{description_text}\n\n¿Pueden ayudarme con más información?"
    else:
        # Mensaje simple
        message = f"¡Hola! Me interesa recibir información sobre {product_name}. ¿Pueden ayudarme?"
    
    encoded_message = quote(message)
    return f"https://wa.me/{WHATSAPP_NUMBER.replace('+', '')}?text={encoded_message}"


def get_latest_products(catalog_data, limit=4):
    """Obtiene los últimos N productos del catálogo (en orden de categoría y luego por producto)"""
    all_products = []
    
    # Recolectar todos los productos de todas las categorías
    for category_name, category_info in catalog_data.items():
        for product in category_info.get('products', []):
            all_products.append(product)
    
    # Retornar los últimos N productos
    return all_products[-limit:] if len(all_products) > limit else all_products


def load_company_info():
    """Carga la información de la empresa desde company_info.txt"""
    info_file = Path(__file__).parent / 'company_info.txt'
    if not info_file.exists():
        return {
            'about': 'Información no disponible',
            'culture': 'Información no disponible',
            'advantages': 'Información no disponible'
        }
    
    content = info_file.read_text(encoding='utf-8')
    sections = content.split('---')
    
    # Procesar cada sección
    result = {
        'about': sections[0].strip() if len(sections) > 0 else '',
        'culture': sections[1].strip() if len(sections) > 1 else '',
        'advantages': sections[2].strip() if len(sections) > 2 else ''
    }
    
    return result


def get_hero_carousel_images():
    """Obtiene las imágenes del carrusel hero desde public/hero-images"""
    hero_images_path = Path(__file__).parent / 'public' / 'hero-images'
    
    if not hero_images_path.exists():
        return []
    
    # Obtener todas las imágenes (jpg, jpeg, png, webp)
    images = []
    for ext in ['jpg', 'jpeg', 'png', 'webp']:
        image_files = sorted(hero_images_path.glob(f'*.{ext}'))
        for image_file in image_files:
            images.append({
                'url': f"/static/hero-images/{image_file.name}",
                'name': image_file.name
            })
    
    return sorted(images, key=lambda x: x['name'])


@app.after_request
def add_cache_headers(response):
    """Agrega headers HTTP de caché apropiados según el tipo de contenido"""
    if request.path.startswith('/static/'):
        # Archivos estáticos: 30 días
        response.cache_control.max_age = 2592000
        response.cache_control.public = True
    elif request.path.startswith('/catalogo/'):
        # Imágenes del catálogo: 7 días
        response.cache_control.max_age = 604800
        response.cache_control.public = True
    elif response.content_type and 'html' in response.content_type:
        # HTML: validar con servidor (no caché local)
        response.cache_control.max_age = 0
        response.cache_control.no_cache = True
    
    return response


@app.get("/admin/cache/clear")
def clear_cache():
    """Endpoint para limpiar el caché (uso administrativo)"""
    global catalog_cache
    catalog_cache.clear()
    return {"status": "success", "message": "Caché limpiado correctamente"}, 200


@app.get("/admin/cache/stats")
def cache_stats():
    """Endpoint para obtener estadísticas del caché"""
    if catalog_cache.data is None:
        return {"cached": False, "ttl_seconds": catalog_cache.ttl_seconds}
    
    time_remaining = catalog_cache.ttl_seconds - (time.time() - catalog_cache.timestamp)
    return {
        "cached": True,
        "products_count": sum(len(cat.get('products', [])) for cat in catalog_cache.data.values()),
        "categories_count": len(catalog_cache.data),
        "cache_created_at": catalog_cache.timestamp,
        "cache_expires_in_seconds": max(0, int(time_remaining)),
        "ttl_seconds": catalog_cache.ttl_seconds
    }


@app.get("/")
def home():
    """Ruta principal - Renderiza la página de inicio"""
    selected_category = request.args.get("categoria", "Todos")
    search = request.args.get("q", "").strip()
    products = PRODUCTS
    
    # Cargar catálogo dinámico
    catalog_data = load_catalog_data()
    
    # Obtener los últimos 4 productos del catálogo
    latest_products = get_latest_products(catalog_data, limit=4)
    
    # Cargar información de la empresa
    company_info = load_company_info()
    
    # Obtener imágenes del carrusel hero
    hero_images = get_hero_carousel_images()
    
    # Crear categorías dinámicas a partir del catálogo
    dynamic_categories = ["Todos"] + list(catalog_data.keys())
    
    # Si la categoría seleccionada está en las dinámicas, usar el catálogo
    if selected_category in dynamic_categories and selected_category != "Todos" and selected_category not in CATEGORIES:
        # La categoría es del catálogo, mostrar productos del catálogo
        # Pero mantener el flujo normal, el catálogo se muestra aparte
        products = []
    elif selected_category in CATEGORIES and selected_category != "Todos":
        # Categoría estática, filtrar productos iniciales
        products = [product for product in products if product["category"] == selected_category]
    
    if search:
        # Buscar en productos iniciales
        products = [product for product in products if search.casefold() in (product["name"] + " " + product["description"] + " " + product["category"]).casefold()]
    
    return render_template(
        "index.html",
        products=products,
        catalog_data=catalog_data,
        latest_products=latest_products,
        company_info=company_info,
        hero_images=hero_images,
        categories=dynamic_categories,
        selected_category=selected_category,
        search=search,
        whatsapp_url=whatsapp_url,
    )


@app.get("/catalogo/<category>/<product>/<filename>")
def serve_catalog_image(category, product, filename):
    """Sirve imágenes del catálogo desde la carpeta Catalogo"""
    file_path = CATALOGO_PATH / category / product / filename
    
    if not file_path.exists():
        return "Imagen no encontrada", 404
    
    # Detectar MIME type basado en la extensión
    ext = file_path.suffix.lower()
    mime_types = {
        '.jpg': 'image/jpeg',
        '.jpeg': 'image/jpeg',
        '.png': 'image/png',
        '.gif': 'image/gif',
        '.webp': 'image/webp',
    }
    mime_type = mime_types.get(ext, 'image/jpeg')
    
    return send_file(file_path, mimetype=mime_type)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", "5000")), debug=False)
