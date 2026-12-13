"""
Ejemplo de configuración de emails para Gang Lian
Este archivo es SOLO UNA REFERENCIA. No la uses directamente.

Para habilitar emails en la aplicación:
1. Descomenta las líneas en app.py
2. Reemplaza los valores con tus credenciales reales
3. Mantén seguras tus contraseñas (usa variables de entorno en producción)
"""

# ==========================================
# OPCIÓN 1: Gmail
# ==========================================
"""
1. Habilitar "Acceso a apps menos seguras" en tu cuenta Google
   https://myaccount.google.com/lesssecureapps

2. En app.py:
   
   app.config['MAIL_SERVER'] = 'smtp.gmail.com'
   app.config['MAIL_PORT'] = 587
   app.config['MAIL_USE_TLS'] = True
   app.config['MAIL_USERNAME'] = 'tu_email@gmail.com'
   app.config['MAIL_PASSWORD'] = 'tu_contraseña'
"""

# ==========================================
# OPCIÓN 2: Hotmail / Outlook
# ==========================================
"""
1. En app.py:
   
   app.config['MAIL_SERVER'] = 'smtp-mail.outlook.com'
   app.config['MAIL_PORT'] = 587
   app.config['MAIL_USE_TLS'] = True
   app.config['MAIL_USERNAME'] = 'tu_email@outlook.com'
   app.config['MAIL_PASSWORD'] = 'tu_contraseña'
"""

# ==========================================
# OPCIÓN 3: SendGrid (Recomendado para producción)
# ==========================================
"""
1. Crear cuenta en SendGrid.com

2. Instalar: pip install sendgrid

3. En app.py:
   
   from sendgrid import SendGridAPIClient
   from sendgrid.helpers.mail import Mail
   
   def send_email(to_email, subject, body):
       message = Mail(
           from_email='noreply@ganglian.com.pe',
           to_emails=to_email,
           subject=subject,
           plain_text_content=body)
       
       try:
           sg = SendGridAPIClient(os.environ.get('SENDGRID_API_KEY'))
           response = sg.send(message)
       except Exception as e:
           print(str(e))
"""

# ==========================================
# OPCIÓN 4: Variables de Entorno (RECOMENDADO)
# ==========================================
"""
En producción, NUNCA guardes credenciales en el código.
Usa variables de entorno:

Windows (PowerShell):
$env:MAIL_USERNAME = 'tu_email@gmail.com'
$env:MAIL_PASSWORD = 'tu_contraseña'

Windows (CMD):
set MAIL_USERNAME=tu_email@gmail.com
set MAIL_PASSWORD=tu_contraseña

Linux/Mac:
export MAIL_USERNAME='tu_email@gmail.com'
export MAIL_PASSWORD='tu_contraseña'

En app.py:
app.config['MAIL_USERNAME'] = os.environ.get('MAIL_USERNAME')
app.config['MAIL_PASSWORD'] = os.environ.get('MAIL_PASSWORD')
"""

# ==========================================
# DESACTIVAR EMAILS EN DESARROLLO
# ==========================================
"""
Para desarrollo sin enviar emails reales:

En app.py:
app.config['MAIL_SUPPRESS_SEND'] = True

O usa carpeta de salida:
app.config['MAIL_DEBUG'] = True
"""
