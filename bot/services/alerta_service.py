async def enviar_alerta(context, user_id, user_data):
    lat = user_data.get("lat", "0")
    lon = user_data.get("lon", "0")

    link = f"https://maps.google.com/?q={lat},{lon}"

    mensagem = f"""
🚨 ALERTA DE SEGURANÇA
Motorista não respondeu!

📍 Localização:
{link}
"""

    # envia para o próprio usuário
    await context.bot.send_message(chat_id=user_id, text=mensagem)

    # envia para contatos
    contatos = user_data.get("contatos", [])

    for numero in contatos:
        await context.bot.send_message(
            chat_id=user_id,
            text=f"📲 Enviar isso para {numero}:\n{mensagem}"
        )