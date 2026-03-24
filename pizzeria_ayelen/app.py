from flask import Flask, render_template, request, jsonify
import firebase_admin
from firebase_admin import credentials, firestore
import os
from datetime import datetime

app = Flask(__name__)

# Inicializar Firebase (reemplaza con tu archivo de credenciales)
cred = credentials.Certificate("path/to/your/firebase-adminsdk.json")
firebase_admin.initialize_app(cred)
db = firestore.client()

# Datos de la pizzeria (también se pueden guardar en Firebase)
PIZZERIA_DATA = {
    "nombre": "Pizzeria Ayelen",
    "direccion": "Pardo 5728, (Opcional: B1663) Bella Vista, Provincia de Buenos Aires",
    "telefono": "01168309183",
    "whatsapp": "1141876561",
    "servicios": ["Entrega a domicilio", "Para llevar", "Consumo en el lugar"],
    "pagos": ["Pagos móviles mediante NFC", "Tarjetas de débito", "Efectivo"],
    "imagenes": [
        "https://maps.app.goo.gl/iTExjujH2GfsomuQA",
        "https://maps.app.goo.gl/JtpwXeq7bRD3iPJ66",
        "https://maps.app.goo.gl/JPj5d8hBALH1jmjm8",
        "https://maps.app.goo.gl/6UDxwNRaPzpcZjwd7",
        "https://maps.app.goo.gl/SbfCqAPncDAUCNE48",
        "https://maps.app.goo.gl/Tfsz2t8dC9voNn5o9",
        "https://maps.app.goo.gl/RYgkQVWEwe9g2eqK9",
        "https://maps.app.goo.gl/sEsyGi8wYbg3MJP26",
        "https://maps.app.goo.gl/T8NtEaDVu3kpNmFJ9"
    ],
    "horarios": {
        "Martes": "11 a.m.–3 p.m. | 7:30–11:30 p.m.",
        "Miércoles": "11 a.m.–3 p.m. | 7:30–11:30 p.m.",
        "Jueves": "11 a.m.–3 p.m. | 7:30–11:30 p.m.",
        "Viernes": "11 a.m.–3 p.m. | 7:30–11:50 p.m.",
        "Sábado": "11 a.m.–3 p.m. | 7:30–11:50 p.m.",
        "Domingo": "7:30–11:50 p.m.",
        "Lunes": "11 a.m.–3 p.m. | 7:30–11:30 p.m."
    }
}

@app.route('/')
def index():
    return render_template('index.html', data=PIZZERIA_DATA)

@app.route('/api/pedidos', methods=['POST'])
def guardar_pedido():
    data = request.json
    pedido = {
        'nombre': data['nombre'],
        'telefono': data['telefono'],
        'direccion': data['direccion'],
        'pedido': data['pedido'],
        'fecha': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    }
    
    db.collection('pedidos').add(pedido)
    return jsonify({'success': True, 'message': 'Pedido enviado correctamente!'})

@app.route('/api/pedidos')
def obtener_pedidos():
    pedidos = [doc.to_dict() for doc in db.collection('pedidos').stream()]
    return jsonify(pedidos)

if __name__ == '__main__':
    app.run(debug=True, port=5000)