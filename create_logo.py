"""
Script para crear el logo de Gang Lian Mining Group SAC
Este script genera un logo PNG profesional basado en el diseño original
"""

from PIL import Image, ImageDraw
import os

def create_gang_lian_logo(output_path='static/logo.png', size=400):
    """
    Crea el logo de Gang Lian Mining Group SAC
    
    El logo consta de:
    - Un círculo rojo con apertura (c)
    - Tres barras azules (edificios)
    - Texto: "GANG LIAN" y "MINING GROUP SAC"
    """
    
    # Colores
    RED = (196, 30, 58)      # Rojo principal
    DARK_BLUE = (26, 58, 82) # Azul oscuro
    WHITE = (255, 255, 255)
    LIGHT_GRAY = (248, 249, 250)
    TEXT_COLOR = (51, 51, 51)
    
    # Crear imagen con fondo
    img = Image.new('RGBA', (size, size), (248, 249, 250, 255))
    draw = ImageDraw.Draw(img)
    
    # Dibujar el círculo rojo (con apertura)
    circle_radius = size // 3
    circle_center_x = size // 2
    circle_center_y = size // 3
    
    # Dibujar arco rojo (círculo con apertura)
    arc_bbox = [
        circle_center_x - circle_radius,
        circle_center_y - circle_radius,
        circle_center_x + circle_radius,
        circle_center_y + circle_radius
    ]
    
    # Dibujar dos arcos para simular el círculo abierto (como "C")
    draw.arc(arc_bbox, start=45, end=315, fill=RED, width=int(size/15))
    
    # Dibujar las tres barras azules (edificios)
    bar_width = size // 20
    bar_height = size // 2.5
    bar_start_y = size // 3 - bar_height // 2
    
    # Posiciones de las barras (respecto al centro del círculo)
    bar_positions = [
        circle_center_x - bar_width * 2.5,  # Barra izquierda
        circle_center_x,                     # Barra centro
        circle_center_x + bar_width * 2.5    # Barra derecha
    ]
    
    # Alturas ligeramente diferentes para efecto visual
    heights = [bar_height, bar_height * 1.15, bar_height * 0.95]
    
    for i, x_pos in enumerate(bar_positions):
        # Dibujar rectángulo (barra/edificio)
        draw.rectangle([
            x_pos - bar_width // 2,
            bar_start_y,
            x_pos + bar_width // 2,
            bar_start_y + heights[i]
        ], fill=DARK_BLUE)
    
    # Guardar imagen
    rgb_img = Image.new('RGB', img.size, (248, 249, 250))
    rgb_img.paste(img, mask=img.split()[3] if img.mode == 'RGBA' else None)
    
    # Crear directorio si no existe
    os.makedirs(os.path.dirname(output_path) if os.path.dirname(output_path) else '.', exist_ok=True)
    
    # Guardar
    rgb_img.save(output_path, 'PNG')
    print(f"✅ Logo creado exitosamente: {output_path}")
    print(f"   Tamaño: {size}x{size} px")
    print(f"   Formato: PNG")

if __name__ == '__main__':
    create_gang_lian_logo('static/logo.png', size=400)
