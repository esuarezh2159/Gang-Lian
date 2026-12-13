"""
Script mejorado para crear el logo de Gang Lian Mining Group SAC
Versión 2 - Con mejor calidad y proporciones
"""

from PIL import Image, ImageDraw
import math

def create_gang_lian_logo_v2(output_path='static/logo.png', size=500):
    """
    Crea el logo de Gang Lian Mining Group SAC con mejor calidad
    
    Componentes:
    - Círculo rojo abierto (C)
    - Tres barras azul oscuro (edificios)
    - Fondo light gray
    """
    
    # Colores exactos
    RED = (196, 30, 58)           # Rojo principal #c41e3a
    DARK_BLUE = (26, 58, 82)      # Azul oscuro #1a3a52
    LIGHT_GRAY = (242, 243, 245)  # Fondo gris claro
    
    # Crear imagen
    img = Image.new('RGB', (size, size), LIGHT_GRAY)
    draw = ImageDraw.Draw(img, 'RGBA')
    
    # Centro del logo
    center_x = size // 2
    center_y = size // 2
    
    # Parámetros del círculo rojo
    circle_radius = size // 3.2
    stroke_width = int(size / 12)
    
    # Dibujar el círculo rojo abierto (arco desde 45° a 315°, abierto arriba)
    # Crear círculo completo primero
    bbox = [
        center_x - circle_radius,
        center_y - circle_radius,
        center_x + circle_radius,
        center_y + circle_radius
    ]
    
    # Dibujar dos arcos para crear el efecto de círculo abierto
    draw.arc(bbox, start=50, end=310, fill=RED, width=stroke_width)
    
    # Parámetros de las barras azules
    bar_width = int(size / 18)
    bar_height = int(size / 2.2)
    bar_start_y = center_y - bar_height // 2
    
    # Espaciado entre barras
    spacing = int(size / 8)
    
    # Posiciones de las tres barras
    bar_x_positions = [
        center_x - spacing,      # Barra izquierda
        center_x,                # Barra central
        center_x + spacing       # Barra derecha
    ]
    
    # Alturas ligeramente diferentes para efecto visual (onda)
    heights = [
        bar_height,
        bar_height * 1.1,  # Un poco más alta
        bar_height * 0.95  # Un poco más baja
    ]
    
    # Dibujar las tres barras azules
    for i, x_pos in enumerate(bar_x_positions):
        left = x_pos - bar_width // 2
        top = bar_start_y
        right = x_pos + bar_width // 2
        bottom = bar_start_y + heights[i]
        
        draw.rectangle([left, top, right, bottom], fill=DARK_BLUE)
    
    # Guardar imagen
    img.save(output_path, 'PNG')
    print(f"✅ Logo mejorado creado exitosamente: {output_path}")
    print(f"   Tamaño: {size}x{size} px")
    print(f"   Colores: Rojo #{RED[0]:02x}{RED[1]:02x}{RED[2]:02x}, Azul #{DARK_BLUE[0]:02x}{DARK_BLUE[1]:02x}{DARK_BLUE[2]:02x}")
    print(f"   Formato: PNG")

if __name__ == '__main__':
    create_gang_lian_logo_v2('static/logo.png', size=500)
