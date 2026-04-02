from database.db import conectar

def salvar_corrida(user_id, valor, tempo):
    conn = conectar()
    cursor = conn.cursor()

    # 🔥 força recriar tabela correta
    cursor.execute("DROP TABLE IF EXISTS corridas")

    cursor.execute("""
    CREATE TABLE corridas (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        valor REAL,
        tempo INTEGER,
        data DATETIME DEFAULT CURRENT_TIMESTAMP
    )
    """)

    # 💾 salva
    cursor.execute(
        "INSERT INTO corridas (user_id, valor, tempo) VALUES (?, ?, ?)",
        (user_id, valor, tempo)
    )

    conn.commit()
    conn.close()