#!/usr/bin/env python3
from PIL import Image, ImageDraw, ImageFilter, ImageOps
import random

# Crear imagen base
width, height = 1200, 800
img = Image.new('RGB', (width, height), color='#e8e8e8')
draw = ImageDraw.Draw(img)

# Fondo: Escritorio de madera (parte inferior)
for y in range(height // 2, height):
    # Gradiente de madera
    shade = 139 + int((y - height // 2) * 30 / (height // 2))
    color = (min(shade, 180), min(int(111 * 0.9), 150), min(int(71 * 0.9), 120))
    draw.line([(0, y), (width, y)], fill=color)

# Ventana/Cielo (parte superior derecha)
for y in range(0, height // 2):
    # Gradiente de cielo azul
    shade = int(135 + y * 60 / (height // 2))
    color = (min(shade, 200), 206 - int(y * 50 / (height // 2)), 235)
    draw.rectangle([(width // 2, y), (width, y + 1)], fill=color)

# Elementos naturales (árboles, plantas)
draw.ellipse([(width * 0.55, 80), (width * 0.75, 180)], fill=(34, 139, 34))
draw.ellipse([(width * 0.70, 120), (width * 0.90, 240)], fill=(46, 139, 87))
draw.ellipse([(width * 0.65, 150), (width * 0.85, 250)], fill=(60, 179, 113))

# Escritorio/Mesa de trabajo
desk_top = height - 350
draw.rectangle([(100, desk_top), (520, height - 50)], fill=(160, 130, 109))
draw.rectangle([(100, desk_top - 20), (520, desk_top)], fill=(180, 150, 120))

# Silla
chair_y = desk_top + 100
draw.ellipse([(40, chair_y), (120, chair_y + 80)], fill=(211, 211, 211))
draw.rectangle([(70, chair_y + 80), (90, chair_y + 180)], fill=(128, 128, 128))

# Monitores en el escritorio
draw.rectangle([(150, desk_top - 100), (280, desk_top - 20)], fill=(51, 51, 51))
draw.rectangle([(320, desk_top - 90), (420, desk_top - 15)], fill=(26, 26, 26))

# Planta decorativa
draw.ellipse([(550, desk_top - 150), (620, desk_top - 50)], fill=(60, 179, 113))
draw.rectangle([(575, desk_top - 50), (595, desk_top)], fill=(139, 69, 19))

# Marcos/fotos en la pared
draw.rectangle([(70, 300), (120, 350)], fill=(220, 220, 220))
draw.rectangle([(75, 305), (115, 345)], fill=(173, 216, 230))

# Efecto de luz natural desde la ventana
img = img.filter(ImageFilter.GaussianBlur(radius=1))

# Guardar imagen
output_path = r'd:\Gang Lian\static\hero-office.jpg'
img.save(output_path, 'JPEG', quality=85)
print("✓ Imagen hero creada: hero-office.jpg")

