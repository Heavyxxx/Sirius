import sqlite3
import os

def inicializar_db():
    """Crea la carpeta data y la estructura SQL si no existen"""
    if not os.path.exists('data'):
        os.makedirs('data')
    
    conn = sqlite3.connect('data/sirius_intelligence.db')
    cursor = conn.cursor()
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS monitoreo_bovino (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            municipio TEXT,
            estado TEXT,
            temperatura REAL,
            humedad REAL,
            nivel_riesgo TEXT,
            fuente_dato TEXT,
            fecha TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    conn.commit()
    conn.close()
    print("✅ Base de Datos SIRIUS: Estructura verificada.")