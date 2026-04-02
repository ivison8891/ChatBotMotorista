from bot.services.audio_service import reconhecer_audio
from bot.services.comando_service import interpretar_comando
from bot.services.corrida_service import salvar_corrida
from database.db import conectar

usuarios = {}

# 🎤 RESPONDER (voz + texto)
async def responder(update, context):
    texto = ""

    # 🎤 ÁUDIO
    if update.message.voice:
        file = await context.bot.get_file(update.message.voice.file_id)

        caminho = "audio.ogg"
        await file.download_to_drive(caminho)

        texto = reconhecer_audio(caminho)

    # ⌨️ TEXTO
    elif update.message.text:
        texto = update.message.text

    else:
        await update.message.reply_text("Envie texto ou áudio 🎤")
        return

    # 🔥 normalizar
    texto = texto.lower().strip()


    # 🧠 interpretar comando
    comando = interpretar_comando(texto)

    # 🚗 CORRIDA
    if comando["tipo"] == "corrida":
        valor = comando["valor"]
        tempo = comando["tempo"]
        user_id = update.message.from_user.id

        # 💾 salvar no banco
        salvar_corrida(user_id, valor, tempo)

        await update.message.reply_text(
            f"🚗 Corrida registrada!\n💰 Valor: R$ {valor}\n⏱ Tempo: {tempo} min"
        )

    else:
        await update.message.reply_text(
            "❌ Não entendi.\n\nExemplos:\n"
            "• corrida 30 20\n"
            "• corrida trinta vinte"
        )


# 📍 SALVAR LOCALIZAÇÃO
async def salvar_localizacao(update, context):
    user_id = update.message.from_user.id

    if update.message.location:
        lat = update.message.location.latitude
        lon = update.message.location.longitude

        if user_id not in usuarios:
            usuarios[user_id] = {}

        usuarios[user_id]["lat"] = lat
        usuarios[user_id]["lon"] = lon

        await update.message.reply_text("📍 Localização salva!")
    else:
        await update.message.reply_text("Envie sua localização 📍")


# 📞 ADICIONAR CONTATO
async def add_contato(update, context):
    user_id = update.message.from_user.id

    if not context.args:
        await update.message.reply_text("Use: /addcontato 11999999999")
        return

    numero = context.args[0]

    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM contatos WHERE user_id=?", (user_id,))
    total = cursor.fetchone()[0]

    if total >= 3:
        await update.message.reply_text("⚠️ Máximo de 3 contatos.")
        return

    cursor.execute(
        "INSERT INTO contatos (user_id, numero) VALUES (?, ?)",
        (user_id, numero)
    )

    conn.commit()
    conn.close()

    await update.message.reply_text("✅ Contato salvo!")