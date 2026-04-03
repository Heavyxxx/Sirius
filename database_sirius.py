import sqlite3

def inicializar_db():
    conn = sqlite3.connect('sirius.db')
    cursor = conn.cursor()

    # Tabla de Nodos (Configuración)
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS nodos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            pais TEXT NOT NULL,
            latitud REAL NOT NULL,
            longitud REAL NOT NULL,
            referencia_tecnica TEXT
        )
    ''')

    # Insertar datos de prueba si está vacía
    cursor.execute("SELECT COUNT(*) FROM nodos")
    if cursor.fetchone()[0] == 0:
        nodos = [
            ('Veracruz', 'México', 19.1738, -96.1342, 'SIRIUS: Nodo Golfo'),
            ('Lagos de Moreno', 'México', 21.3533, -101.9150, 'SIRIUS: Nodo Bajío'),
            ('Torreon', 'México', 25.5439, -103.4190, 'SIRIUS: Nodo Laguna'),
            ('Sao Paulo', 'Brasil', -23.5505, -46.6333, 'SIRIUS: Nodo Sudamérica')
        ]
        cursor.executemany('INSERT INTO nodos (nombre, pais, latitud, longitud, referencia_tecnica) VALUES (?,?,?,?,?)', nodos)
        conn.commit()
    conn.close()
    print("✅ Base de datos SIRIUS lista.")

if __name__ == "__main__":
    inicializar_db()