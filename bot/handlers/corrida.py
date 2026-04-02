import asyncio

usuarios = {}

async  def iniciar(update, context):
    user_id = update.message.from_user.id

    # verificar argumento
    if not context.args:
        await update.message.reply_text("Use: /iniciar 20 (tempo em minutos)")
        return

    try:
        tempo = int(context.args[0]) * 60  # minutos → segundos
    except:
        await update.message.reply_text("Digite um número válido.")
        return

    usuarios[user_id] = {
        "tempo": tempo,
        "respondeu": False,
        "status": "em_viagem"
    }

    await update.message.reply_text("🚗 Corrida iniciada!")

    # inicia monitoramento
    asyncio.create_task(monitorar_viagem(update, context, user_id, tempo))


async def monitorar_viagem(update, context, user_id, tempo):
    # metade do tempo
    await asyncio.sleep(tempo / 2)

    await context.bot.send_message(
        chat_id=user_id,
        text="❓ Você está bem?"
    )

    # espera resposta
    await asyncio.sleep(120)

    if not usuarios[user_id]["respondeu"]:
        await context.bot.send_message(
            chat_id=user_id,
            text="⚠️ Não respondeu... vou perguntar novamente."
        )

        # espera até o final
        await asyncio.sleep(tempo / 2)

        if usuarios[user_id]["status"] == "em_viagem":
            await context.bot.send_message(
                chat_id=user_id,
                text="🚨 Última tentativa: você está bem?"
            )