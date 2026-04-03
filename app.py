from flask import Flask, render_template, jsonify

app = Flask(__name__)

# --- TU BASE DE DATOS REAL (nodos_db.json) ---
nodos_db = [
    {"nombre": "Tuxpan - Cuenca Lechera", "latitud": 20.95, "longitud": -97.4, "pais": "México", "referencia_tecnica": "Zona de alta densidad. Vigilancia por humedad extrema y posibles vectores.", "temperatura": 32, "humedad": 85, "nivel_riesgo": "Alto"},
    {"nombre": "Torreón - Comarca Lagunera", "latitud": 25.54, "longitud": -103.4, "pais": "México", "referencia_tecnica": "Control de estrés calórico en ganado bovino intensivo. Sin brotes activos.", "temperatura": 35, "humedad": 20, "nivel_riesgo": "Medio"},
    {"nombre": "Lagos de Moreno - Altos", "latitud": 21.35, "longitud": -101.93, "pais": "México", "referencia_tecnica": "Zona estable. Monitoreo de rutina en establos locales.", "temperatura": 24, "humedad": 45, "nivel_riesgo": "Bajo"},
    {"nombre": "Villahermosa - Pantanos", "latitud": 17.98, "longitud": -92.93, "pais": "México", "referencia_tecnica": "ALERTA: Inundaciones detectadas. Alto riesgo de enfermedades podales.", "temperatura": 31, "humedad": 92, "nivel_riesgo": "Alto"},
    {"nombre": "Mérida - Zona Oriente", "latitud": 20.96, "longitud": -89.61, "pais": "México", "referencia_tecnica": "Vigilancia preventiva por temporada de garrapata.", "temperatura": 34, "humedad": 70, "nivel_riesgo": "Medio"},
    {"nombre": "Tepatitlán - Región Centro", "latitud": 20.81, "longitud": -102.76, "pais": "México", "referencia_tecnica": "Estatus libre de enfermedades notificables. Zona de control sanitario.", "temperatura": 22, "humedad": 40, "nivel_riesgo": "Bajo"},
    {"nombre": "Buenos Aires - La Pampa", "latitud": -36.62, "longitud": -64.29, "pais": "Argentina", "referencia_tecnica": "Zona núcleo ganadera. Estatus sanitario estable, monitoreo estacional.", "temperatura": 22, "humedad": 50, "nivel_riesgo": "Bajo"},
    {"nombre": "Mato Grosso - Pantanal", "latitud": -16.35, "longitud": -56.66, "pais": "Brasil", "referencia_tecnica": "Vigilancia activa por fiebre aftosa en zona frontera.", "temperatura": 33, "humedad": 75, "nivel_riesgo": "Alto"},
    {"nombre": "Texas - Amarillo Cattle Feedlots", "latitud": 35.22, "longitud": -101.83, "pais": "EE.UU.", "referencia_tecnica": "Alta concentración de ganado. Monitoreo de calidad de aire.", "temperatura": 28, "humedad": 35, "nivel_riesgo": "Medio"},
    {"nombre": "Queensland - Outback Station", "latitud": -23.44, "longitud": 144.25, "pais": "Australia", "referencia_tecnica": "Zona de pastoreo extensivo. Riesgo por sequía extrema.", "temperatura": 38, "humedad": 15, "nivel_riesgo": "Medio"},
    {"nombre": "Baja Sajonia - Norte", "latitud": 52.63, "longitud": 9.84, "pais": "Alemania", "referencia_tecnica": "Producción lechera tecnificada. Control estricto de tuberculosis.", "temperatura": 15, "humedad": 60, "nivel_riesgo": "Bajo"},
    {"nombre": "Chihuahua - Zona Serrana", "latitud": 28.63, "longitud": -106.08, "pais": "México", "referencia_tecnica": "Exportación de becerros en pie. Certificación de zona libre.", "temperatura": 20, "humedad": 30, "nivel_riesgo": "Bajo"},
    {"nombre": "Bogotá - Sabana Norte", "latitud": 4.85, "longitud": -74.05, "pais": "Colombia", "referencia_tecnica": "Ganado de altura.", "temperatura": 18, "humedad": 70, "nivel_riesgo": "Bajo"},
    {"nombre": "San Pedro - Región Oriental", "latitud": -24.08, "longitud": -56.32, "pais": "Paraguay", "referencia_tecnica": "Monitoreo de brucelosis.", "temperatura": 30, "humedad": 80, "nivel_riesgo": "Alto"},
    {"nombre": "Alberta - Calgary Plains", "latitud": 51.04, "longitud": -114.07, "pais": "Canadá", "referencia_tecnica": "Protección contra frío extremo.", "temperatura": 5, "humedad": 40, "nivel_riesgo": "Bajo"}
]

@app.route('/')
def dashboard():
    return render_template('dashboard.html')

@app.route('/mapa')
def nexus():
    return render_template('mapa.html')

@app.route('/api/v1/nodos')
def api_nodos():
    return jsonify(nodos_db)

@app.route('/ethos_preview')
def ethos():
    # Esta ruta cargará el archivo que acabamos de crear
    return render_template('ethos.html')

if __name__ == '__main__':
    app.run(debug=True, port=5000)