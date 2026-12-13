"""
Script para crear el logo completo de Gang Lian con texto
Logo: Icono (círculo rojo + barras azules) + Texto
"""

from PIL import Image, ImageDraw, ImageFont
import os

def create_complete_logo(output_path='static/logo.png', width=600, height=400):
    """
    Crea el logo completo de Gang Lian con:
    - Icono (círculo rojo + barras azules)
    - Texto: "GANG LIAN" y "MINING GROUP SAC"
    """
    
    # Colores
    RED = (196, 30, 58)           # Rojo principal #c41e3a
    DARK_BLUE = (26, 58, 82)      # Azul oscuro #1a3a52
    LIGHT_GRAY = (242, 243, 245)  # Fondo gris claro
    TEXT_COLOR = (51, 51, 51)     # Texto gris oscuro
    
    # Crear imagen
    img = Image.new('RGB', (width, height), LIGHT_GRAY)
    draw = ImageDraw.Draw(img)
    
    # ========== PARTE 1: DIBUJAR ICONO ==========
    
    # Centro del icono (lado izquierdo)
    icon_center_x = int(width * 0.25)
    icon_center_y = int(height * 0.4)
    
    # Parámetros del círculo rojo
    circle_radius = int(height * 0.25)
    stroke_width = int(height / 10)
    
    # Dibujar el círculo rojo abierto (arco desde 50° a 310°)
    bbox = [
        icon_center_x - circle_radius,
        icon_center_y - circle_radius,
        icon_center_x + circle_radius,
        icon_center_y + circle_radius
    ]
    
    draw.arc(bbox, start=50, end=310, fill=RED, width=stroke_width)
    
    # Parámetros de las barras azules
    bar_width = int(height / 20)
    bar_height = int(height * 0.5)
    bar_start_y = icon_center_y - bar_height // 2
    
    # Espaciado entre barras
    spacing = int(height / 10)
    
    # Posiciones de las tres barras
    bar_positions = [
        icon_center_x - spacing,      # Barra izquierda
        icon_center_x,                # Barra central
        icon_center_x + spacing       # Barra derecha
    ]
    
    # Alturas ligeramente diferentes
    heights = [
        bar_height,
        bar_height * 1.1,
        bar_height * 0.95
    ]
    
    # Dibujar las tres barras azules
    for i, x_pos in enumerate(bar_positions):
        left = x_pos - bar_width // 2
        top = bar_start_y
        right = x_pos + bar_width // 2
        bottom = bar_start_y + heights[i]
        
        draw.rectangle([left, top, right, bottom], fill=DARK_BLUE)
    
    # ========== PARTE 2: DIBUJAR TEXTO ==========
    
    # Posición del texto (lado derecho)
    text_start_x = int(width * 0.5)
    text_start_y = int(height * 0.2)
    
    # Intentar usar fuentes del sistema
    try:
        # Intentar con Arial (disponible en Windows)
        title_font = ImageFont.truetype("C:\\Windows\\Fonts\\arial.ttf", int(height * 0.15))
        subtitle_font = ImageFont.truetype("C:\\Windows\\Fonts\\arial.ttf", int(height * 0.08))
    except:
        try:
            # Fallback: usar Courier
            title_font = ImageFont.truetype("C:\\Windows\\Fonts\\cour.ttf", int(height * 0.15))
            subtitle_font = ImageFont.truetype("C:\\Windows\\Fonts\\cour.ttf", int(height * 0.08))
        except:
            # Si no funciona, usar fuente por defecto
            title_font = ImageFont.load_default()
            subtitle_font = ImageFont.load_default()
    
    # Dibujar texto "GANG LIAN"
    main_text = "GANG LIAN"
    # Calcular posición centrada en el área de texto
    bbox = draw.textbbox((0, 0), main_text, font=title_font)
    text_width = bbox[2] - bbox[0]
    
    draw.text(
        (text_start_x, text_start_y),
        main_text,
        fill=TEXT_COLOR,
        font=title_font
    )
    
    # Dibujar texto "MINING GROUP SAC"
    sub_text = "MINING GROUP SAC"
    draw.text(
        (text_start_x, text_start_y + int(height * 0.18)),
        sub_text,
        fill=TEXT_COLOR,
        font=subtitle_font
    )
    
    # Crear directorio si no existe
    os.makedirs(os.path.dirname(output_path) if os.path.dirname(output_path) else '.', exist_ok=True)
    
    # Guardar imagen
    img.save(output_path, 'PNG')
    print(f"✅ Logo completo creado exitosamente: {output_path}")
    print(f"   Tamaño: {width}x{height} px")
    print(f"   Incluye: Icono + Texto (GANG LIAN / MINING GROUP SAC)")
    print(f"   Formato: PNG")

if __name__ == '__main__':
    create_complete_logo('static/logo.png', width=700, height=350)
