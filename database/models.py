import sqlite3

def criar_tabelas():
    conn = sqlite3.connect("dados.db")
    cursor = conn.cursor()

    # contatos
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS contatos (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        numero TEXT
    )
    """)

    # corridas (cria se não existir)
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS corridas (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        valor REAL
    )
    """)

    # 🔥 GARANTE QUE A COLUNA TEMPO EXISTE
    try:
        cursor.execute("ALTER TABLE corridas ADD COLUMN tempo INTEGER")
    except:
        pass  # já existe, ignora

    # 🔥 GARANTE DATA
    try:
        cursor.execute("ALTER TABLE corridas ADD COLUMN data DATETIME DEFAULT CURRENT_TIMESTAMP")
    except:
        pass

    conn.commit()
    conn.close()