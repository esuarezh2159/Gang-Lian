# Configuración de Producción para PythonAnywhere
import os
from dotenv import load_dotenv

# Cargar variables de entorno desde .env
load_dotenv()

class Config:
    """Configuración base"""
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-secret-key-change-in-production'
    DEBUG = False
    TESTING = False

class ProductionConfig(Config):
    """Configuración para Producción (PythonAnywhere)"""
    DEBUG = False
    TESTING = False
    
    # Email Configuration
    MAIL_SERVER = os.environ.get('MAIL_SERVER', 'smtp.gmail.com')
    MAIL_PORT = int(os.environ.get('MAIL_PORT', 587))
    MAIL_USE_TLS = os.environ.get('MAIL_USE_TLS', True)
    MAIL_USERNAME = os.environ.get('MAIL_USERNAME')
    MAIL_PASSWORD = os.environ.get('MAIL_PASSWORD')
    
    # Security
    SESSION_COOKIE_SECURE = True
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = 'Lax'
    
    # Static files
    STATIC_FOLDER = os.path.join(os.path.dirname(__file__), 'static')
    TEMPLATE_FOLDER = os.path.join(os.path.dirname(__file__), 'templates')

class DevelopmentConfig(Config):
    """Configuración para Desarrollo"""
    DEBUG = True
    TESTING = False

class TestingConfig(Config):
    """Configuración para Testing"""
    DEBUG = False
    TESTING = True
    WTF_CSRF_ENABLED = False

# Seleccionar configuración basada en el ambiente
config = {
    'production': ProductionConfig,
    'development': DevelopmentConfig,
    'testing': TestingConfig,
    'default': DevelopmentConfig
}

def get_config(env=None):
    """Obtener la configuración apropiada"""
    if env is None:
        env = os.environ.get('FLASK_ENV', 'development')
    return config.get(env, config['default'])
