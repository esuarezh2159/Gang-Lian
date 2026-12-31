import os
import time
from urllib.parse import quote
from pathlib import Path
from flask import Flask, render_template, request, send_file

app = Flask(__name__, static_folder='static', static_url_path='/static')

# ===== SISTEMA DE CACHÉ =====
class CatalogCache:
    """Caché con TTL para el catálogo dinámico"""
    def __init__(self, ttl_seconds=600):
        self.ttl_seconds = ttl_seconds
        self.data = None
        self.timestamp = None
        self.catalog_path = None

    def is_valid(self, catalog_path):
        if self.data is None or self.timestamp is None:
            return False
        if time.time() - self.timestamp > self.ttl_seconds:
            return False
        if self.catalog_path != catalog_path:
            return False
        return True

    def get(self, catalog_path):
        if self.is_valid(catalog_path):
            return self.data
        return None

    def set(self, data, catalog_path):
        self.data = data
        self.timestamp = time.time()
        self.catalog_path = catalog_path

    def clear(self):
        self.data = None
        self.timestamp = None
        self.catalog_path = None


catalog_cache = CatalogCache(ttl_seconds=600)

CATALOGO_PATH = Path(__file__).parent / 'Catalogo'
WHATSAPP_NUMBER = "+51974864315"


def load_catalog_data():
    """Carga dinámicamente todas las categorías y productos del catálogo con caché"""
    global catalog_cache

    cached_data = catalog_cache.get(CATALOGO_PATH)
    if cached_data is not None:
        return cached_data

    categories = {}

    if not CATALOGO_PATH.exists():
        catalog_cache.set(categories, CATALOGO_PATH)
        return categories

    for category_folder in sorted(CATALOGO_PATH.iterdir()):
        if not category_folder.is_dir():
            continue

        category_name = category_folder.name.replace('_', ' ')

        category_info_file = category_folder / 'info.txt'
        category_desc = ""
        if category_info_file.exists():
            category_desc = category_info_file.read_text(encoding='utf-8')

        products = []

        for product_folder in sorted(category_folder.iterdir()):
            if not product_folder.is_dir() or product_folder.name.startswith('.'):
                continue

            folder_name = product_folder.name
            parts = folder_name.split('-', 1)

            # Soportar formato "ID-NOMBRE" (ej: P001-MODELO_BASICO) o solo "ID" (ej: K9006)
            if len(parts) >= 2:
                product_id = parts[0]
                product_name = parts[1].replace('_', ' ')
            else:
                product_id = folder_name
                product_name = folder_name

            info_file = product_folder / 'info.txt'
            description = ""
            if info_file.exists():
                description = info_file.read_text(encoding='utf-8')

            # Buscar imagen principal "imagen 1.ext" (CON espacio obligatorio)
            primary_image = None
            for img_ext in ['jpg', 'jpeg', 'png', 'webp', 'JPG', 'JPEG', 'PNG', 'WEBP']:
                img_file = product_folder / f'imagen 1.{img_ext}'
                if img_file.exists():
                    primary_image = f"/catalogo/{category_folder.name}/{folder_name}/{img_file.name}"
                    break

            if not primary_image:
                primary_image = "/static/no-image.svg"

            # Buscar todas las imágenes para la galería
            images = []
            for img_ext in ['jpg', 'jpeg', 'png', 'webp', 'JPG', 'JPEG', 'PNG', 'WEBP']:
                img_files = sorted(product_folder.glob(f'imagen *.{img_ext}'))
                for img_file in img_files:
                    image_url = f"/catalogo/{category_folder.name}/{folder_name}/{img_file.name}"
                    if image_url not in images:
                        images.append(image_url)

            if not images:
                images = [primary_image]

            products.append({
                "id": product_id,
                "name": product_name,
                "folder": folder_name,
                "category_folder": category_folder.name,
                "description": description,
                "image": primary_image,
                "images": images,
                "label": "NUEVO",
            })

        if products:
            categories[category_name] = {
                "description": category_desc,
                "products": products,
                "folder": category_folder.name
            }

    catalog_cache.set(categories, CATALOGO_PATH)
    return categories


def whatsapp_url(product_name, product_description=""):
    """Genera URL de WhatsApp con mensaje del producto formateado"""
    def get_section(text, start, ends):
        if start not in text:
            return ''
        section = text.split(start)[1]
        for end in ends:
            if end in section:
                section = section.split(end)[0]
        return section.strip()

    if product_description:
        raw = product_description
        descripcion = get_section(raw, 'Descripción:', ['Usos:', 'Características:', 'Especificaciones:'])
        usos        = get_section(raw, 'Usos:',        ['Características:', 'Especificaciones:', 'Diseños'])
        caract      = get_section(raw, 'Características:', ['Especificaciones:', 'Usos:', 'Diseños'])
        specs       = get_section(raw, 'Especificaciones:', ['Usos:', 'Características:', 'Diseños'])

        lines = [
            "🏢 *GANG LIAN — Consulta de Producto*",
            "━━━━━━━━━━━━━━━━━━━━",
            f"📦 *{product_name}*",
        ]
        if descripcion:
            lines += ["", "📋 *Descripción*", descripcion]
        if usos:
            lines += ["", "✅ *Usos*", usos]
        if caract:
            lines += ["", "⚙️ *Características*", caract]
        if specs:
            lines += ["", "📐 *Especificaciones*", specs]
        lines += [
            "",
            "━━━━━━━━━━━━━━━━━━━━",
            "💬 Hola, me interesa este producto. ¿Podrían brindarme más información sobre disponibilidad y precio?",
        ]
        message = "\n".join(lines)
    else:
        message = (
            f"🏢 *GANG LIAN — Consulta de Producto*\n"
            f"━━━━━━━━━━━━━━━━━━━━\n"
            f"📦 *{product_name}*\n\n"
            f"💬 Hola, me interesa este producto. ¿Podrían brindarme más información sobre disponibilidad y precio?"
        )

    return f"https://wa.me/{WHATSAPP_NUMBER.replace('+', '')}?text={quote(message)}"


def get_latest_products(catalog_data, limit=4):
    """Obtiene los últimos N productos del catálogo"""
    all_products = []
    for category_name, category_info in catalog_data.items():
        for product in category_info.get('products', []):
            all_products.append(product)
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
    return {
        'about': sections[0].strip() if len(sections) > 0 else '',
        'culture': sections[1].strip() if len(sections) > 1 else '',
        'advantages': sections[2].strip() if len(sections) > 2 else ''
    }


def get_hero_carousel_images():
    """Obtiene las imágenes del carrusel hero desde public/hero-images"""
    hero_images_path = Path(__file__).parent / 'public' / 'hero-images'
    if not hero_images_path.exists():
        return []
    images = []
    for ext in ['jpg', 'jpeg', 'png', 'webp']:
        for image_file in sorted(hero_images_path.glob(f'*.{ext}')):
            images.append({'url': f"/hero-images/{image_file.name}", 'name': image_file.name})
    return sorted(images, key=lambda x: x['name'])


@app.after_request
def add_cache_headers(response):
    """Agrega headers HTTP de caché apropiados"""
    if request.path.startswith('/static/'):
        response.cache_control.max_age = 2592000
        response.cache_control.public = True
    elif request.path.startswith('/catalogo/'):
        response.cache_control.max_age = 604800
        response.cache_control.public = True
    elif response.content_type and 'html' in response.content_type:
        response.cache_control.max_age = 0
        response.cache_control.no_cache = True
    return response


@app.route('/hero-images/<filename>')
def serve_hero_image(filename):
    """Sirve imágenes del carrusel hero"""
    allowed_files = ['hero-1.jpg', 'hero-2.jpg', 'hero-3.jpg', 'hero-4.jpg']
    if filename not in allowed_files:
        return "File not found", 404
    file_path = Path(__file__).parent / 'static' / 'hero-images' / filename
    if not file_path.exists():
        return "File not found", 404
    return send_file(str(file_path), mimetype='image/jpeg')


@app.get("/admin/cache/clear")
def clear_cache():
    """Limpia el caché del catálogo"""
    global catalog_cache
    catalog_cache.clear()
    return {"status": "success", "message": "Caché limpiado correctamente"}, 200


@app.get("/admin/cache/stats")
def cache_stats():
    """Estadísticas del caché"""
    if catalog_cache.data is None:
        return {"cached": False, "ttl_seconds": catalog_cache.ttl_seconds}
    time_remaining = catalog_cache.ttl_seconds - (time.time() - catalog_cache.timestamp)
    products_by_category = {}
    total_products = 0
    for cat_name, cat_data in catalog_cache.data.items():
        count = len(cat_data.get('products', []))
        products_by_category[cat_name] = count
        total_products += count
    return {
        "cached": True,
        "products_count": total_products,
        "categories_count": len(catalog_cache.data),
        "products_by_category": products_by_category,
        "cache_expires_in_seconds": max(0, int(time_remaining)),
        "ttl_seconds": catalog_cache.ttl_seconds
    }


@app.get("/")
def home():
    """Ruta principal"""
    selected_category = request.args.get("categoria", "Todos")
    search = request.args.get("q", "").strip()

    catalog_data = load_catalog_data()
    latest_products = get_latest_products(catalog_data, limit=4)
    company_info = load_company_info()
    hero_images = get_hero_carousel_images()
    dynamic_categories = ["Todos"] + list(catalog_data.keys())

    return render_template(
        "index.html",
        catalog_data=catalog_data,
        latest_products=latest_products,
        company_info=company_info,
        hero_images=hero_images,
        categories=dynamic_categories,
        selected_category=selected_category,
        search=search,
        whatsapp_url=whatsapp_url,
        timestamp=int(time.time()),
    )


@app.get("/catalogo/<category>/<product>/<filename>")
def serve_catalog_image(category, product, filename):
    """Sirve imágenes del catálogo"""
    file_path = CATALOGO_PATH / category / product / filename
    if not file_path.exists():
        return "Imagen no encontrada", 404
    ext = file_path.suffix.lower()
    mime_types = {'.jpg': 'image/jpeg', '.jpeg': 'image/jpeg', '.png': 'image/png', '.gif': 'image/gif', '.webp': 'image/webp'}
    return send_file(file_path, mimetype=mime_types.get(ext, 'image/jpeg'))


if __name__ == "__main__":
    catalog_cache.clear()
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", "5000")), debug=False)
