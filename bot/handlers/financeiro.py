from database.db import conectar

async def registrar(update, context):
    user_id = update.message.from_user.id

    try:
        valor = float(context.args[0])
        gasto = float(context.args[1]) if len(context.args) > 1 else 0
    except:
        await update.message.reply_text("Use: /registrar 20 5")
        return

    conn = conectar()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO corridas (user_id, valor, gasto) VALUES (?, ?, ?)",
        (user_id, valor, gasto)
    )

    conn.commit()
    conn.close()

    await update.message.reply_text("✅ Corrida registrada!")