from flask import Flask, request, jsonify
from flask_cors import CORS
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

app = Flask(__name__)
CORS(app) 

# =========================================================
# CONFIGURACIÓN DEL SERVIDOR DE CORREO (Gmail)
# =========================================================

SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587
EMISOR_CORREO = "velareescape@gmail.com"        # <-- aca el correo
EMISOR_PASSWORD = "aaygrlrrziutvnvh"       # <-- aca la contraseña de aplicacion de google

@app.route('/enviar-correo', methods=['POST'])
def enviar_correo():
    
    nombre = request.form.get('nombre')
    correo_cliente = request.form.get('email')
    asunto = request.form.get('asunto')
    mensaje_cliente = request.form.get('mensaje')

    correo_docente = "cochoa19@icloud.com" # <-- ACA EL CORREO DEL DESTINATARIO O DEL PROFEEEE

    try:
        
        server = smtplib.SMTP(SMTP_SERVER, SMTP_PORT)
        server.starttls()  
        server.login(EMISOR_CORREO, EMISOR_PASSWORD)

        msg = MIMEMultipart()
        msg['From'] = EMISOR_CORREO
        msg['To'] = correo_docente
        msg['Subject'] = f"✓ PRUEBA VERIFICABLE: {asunto}"

        cuerpo_html = f"""
        <html>
            <body style="font-family: Arial, sans-serif; line-height: 1.6; color: #333;">
                <div style="max-width: 600px; margin: 0 auto; border: 1px solid #d4af37; padding: 20px; border-radius: 8px;">
                    <h2 style="color: #d4af37; border-bottom: 2px solid #d4af37; padding-bottom: 10px;">
                        Velaré Escape — Evidencia de Entrega
                    </h2>
                    <p>Hola profe,</p>
                    <p>Este es un <strong>correo automatizado verificable</strong> enviado desde el backend en Python para demostrar el correcto funcionamiento del formulario de contacto.</p>
                    
                    <div style="background-color: #f9f9f9; padding: 15px; border-left: 4px solid #d4af37; margin: 20px 0;">
                        <p><strong>Remitente (Estudiante/Cliente):</strong> {nombre}</p>
                        <p><strong>Correo de contacto:</strong> {correo_cliente}</p>
                        <p><strong>Asunto:</strong> {asunto}</p>
                        <p><strong>Mensaje enviado:</strong><br><em>"{mensaje_cliente}"</em></p>
                    </div>
                    
                    <p style="font-size: 12px; color: #777; text-align: center; margin-top: 30px;">
                        Backend desarrollado en Python con Flask © 2026.
                    </p>
                </div>
            </body>
        </html>
        """
        msg.attach(MIMEText(cuerpo_html, 'html'))

        server.sendmail(EMISOR_CORREO, correo_docente, msg.as_string())
        server.quit()

        return jsonify({"status": "success", "message": "Correo enviado con éxito"}), 200

    except Exception as e:
        # Si algo falla en el envío, retornamos el error en formato JSON (Código 500)
        return jsonify({"status": "error", "message": str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5000)