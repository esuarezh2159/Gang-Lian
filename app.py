from flask import Flask, render_template, request, jsonify
from flask_mail import Mail, Message
import os
from dotenv import load_dotenv

# Cargar variables de entorno
load_dotenv()

app = Flask(__name__)
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'your-secret-key-here')

# Configuración de email (opcional)
app.config['MAIL_SERVER'] = os.environ.get('MAIL_SERVER', 'smtp.gmail.com')
app.config['MAIL_PORT'] = int(os.environ.get('MAIL_PORT', 587))
app.config['MAIL_USE_TLS'] = os.environ.get('MAIL_USE_TLS', True)
app.config['MAIL_USERNAME'] = os.environ.get('MAIL_USERNAME', 'tu_email@gmail.com')
app.config['MAIL_PASSWORD'] = os.environ.get('MAIL_PASSWORD', 'tu_contraseña')

# Configuración de seguridad para producción
if not app.debug:
    app.config['SESSION_COOKIE_SECURE'] = True
    app.config['SESSION_COOKIE_HTTPONLY'] = True
    app.config['SESSION_COOKIE_SAMESITE'] = 'Lax'

mail = Mail(app)

# Datos de la empresa
EMPRESA_INFO = {
    'nombre': 'Gang Lian',
    'subtitulo': 'Mining Group SAC',
    'descripcion': 'Líderes en soluciones integrales de office con más de 16 años de experiencia',
    'telefono': '+51 (1) 2345-6789',
    'email': 'info@ganglian.com.pe',
    'ubicacion': 'Lima, Perú',
    'años_experiencia': 16,
    'empleados': 500,
    'clientes': 50,
    'fundacion': 2008,
}

SERVICIOS = [
    {
        'titulo': 'Extracción Minera',
        'descripcion': 'Extracción segura y eficiente de minerales con tecnología de última generación.',
        'icono': 'mountain'
    },
    {
        'titulo': 'Procesamiento',
        'descripcion': 'Procesamiento de minerales con estándares internacionales de calidad.',
        'icono': 'industry'
    },
    {
        'titulo': 'Distribución',
        'descripcion': 'Logística y distribución confiable a nivel nacional e internacional.',
        'icono': 'box'
    },
    {
        'titulo': 'Sostenibilidad',
        'descripcion': 'Compromiso con prácticas mineras responsables y ambiental.',
        'icono': 'leaf'
    }
]

PRODUCTOS = [
    {
        'codigo': 'ET172-HD',
        'nombre': 'Escritorio de Piso con Altura Regulable',
        'modelo': 'Modelo de Entrada',
        'descripcion': 'Escritorio regulable en altura para oficina o hogar con estructura robusta.',
        'caracteristicas': [
            'Un Solo Motor',
            '2 Etapas',
            'Columna Cilíndrica'
        ],
        'especificaciones': {
            'capacidad': '154.3 lb / 70 kg',
            'dimensiones': '(39.4"-63.0") x (19.7"-31.7") / (1000-1600) x (500-800) mm',
            'altura': '27.9"-47.6" / 710-1210 mm',
            'recorrido': '19.7" / 500 mm',
            'velocidad': '20 mm/s',
            'colores': ['Blanco + Blanco', 'Blanco + Roble', 'Negro + Veta Gris']
        },
        'pagina': '04'
    },
    {
        'codigo': 'ET227(IB)-HD',
        'nombre': 'Escritorio Regulable Rentable',
        'modelo': 'Modelo de Entrada, Rentable',
        'descripcion': 'Logra la funcionalidad ergonómica a un precio accesible.',
        'caracteristicas': [
            'Motor Silencioso',
            '2 Etapas',
            'Columna Reforzada'
        ],
        'especificaciones': {
            'capacidad': '176.4 lb / 80 kg',
            'dimensiones': '(39.4"-63.0") x (19.7"-31.7") / (1000-1600) x (500-800) mm',
            'altura': '28.3"-47.2" / 720-1200 mm',
            'recorrido': '19.7" / 500 mm',
            'velocidad': '18 mm/s',
            'colores': ['Blanco + Blanco', 'Negro + Gris', 'Roble + Blanco']
        },
        'pagina': '05'
    },
    {
        'codigo': 'GET223/GET223PRO',
        'nombre': 'Controlador de Mano Inteligente',
        'modelo': 'Controlador Premium',
        'descripcion': 'Operación con botones simples para ajuste de altura del escritorio.',
        'caracteristicas': [
            'Control Táctil',
            'Memoria de Posiciones',
            'Display Digital'
        ],
        'especificaciones': {
            'capacidad': '154.3 lb / 70 kg',
            'dimensiones': '(39.4"-63.0") x (19.7"-31.7") / (1000-1600) x (500-800) mm',
            'altura': '27.9"-47.6" / 710-1210 mm',
            'recorrido': '19.7" / 500 mm',
            'velocidad': '20 mm/s',
            'colores': ['Blanco + Blanco', 'Blanco + Roble', 'Negro + Veta Gris']
        },
        'pagina': '14'
    }
]

@app.route('/')
def index():
    return render_template('index.html', 
                         empresa=EMPRESA_INFO,
                         servicios=SERVICIOS,
                         productos=PRODUCTOS)

@app.route('/api/contacto', methods=['POST'])
def enviar_contacto():
    try:
        datos = request.get_json()
        nombre = datos.get('nombre')
        email = datos.get('email')
        asunto = datos.get('asunto')
        mensaje = datos.get('mensaje')
        
        if not all([nombre, email, asunto, mensaje]):
            return jsonify({'error': 'Todos los campos son requeridos'}), 400
        
        # Aquí puedes implementar el envío de email
        # msg = Message(
        #     subject=f"Nuevo contacto: {asunto}",
        #     recipients=['info@ganglian.com.pe'],
        #     body=f"De: {nombre} ({email})\n\n{mensaje}"
        # )
        # mail.send(msg)
        
        return jsonify({'success': True, 'mensaje': 'Mensaje enviado correctamente'}), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/servicios')
def get_servicios():
    return jsonify(SERVICIOS)

@app.route('/api/productos')
def get_productos():
    return jsonify(PRODUCTOS)

@app.route('/api/empresa')
def get_empresa():
    return jsonify(EMPRESA_INFO)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
