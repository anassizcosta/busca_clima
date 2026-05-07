import sqlite3

def inicializar_db():
    conn = sqlite3.connect('busca_clima.db')
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS historico_clima (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            cidade TEXT NOT NULL,
            data TEXT NOT NULL,
            umidade INTEGER,
            vento REAL,
            precipitacao REAL,
            temp_min REAL,
            temp_max REAL,
            UNIQUE(cidade, data)
        )
    ''')
    conn.commit()
    conn.close()