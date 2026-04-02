
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes
from bot.handlers.corrida import iniciar
from telegram.ext import MessageHandler, filters
from bot.handlers.seguranca import responder
from bot.services.audio_service import reconhecer_audio
from bot.handlers.seguranca import salvar_localizacao, add_contato
from telegram.ext import MessageHandler, filters
from database.models import criar_tabelas
from bot.handlers.usuario import registrar_usuario



TOKEN = "8607780530:AAGd4Rl319FCgXLm-kKtHvQIhqJHtl1Ryeo"

# comando /start
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("🚀 Bot funcionando! Bem-vindo.")

# comando /teste
async def teste(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("✅ Tudo certo por aqui!")

# iniciar bot
app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("teste", teste))
app.add_handler(CommandHandler("iniciar", iniciar))
app.add_handler(MessageHandler(filters.TEXT | filters.VOICE, responder))
app.add_handler(MessageHandler(filters.LOCATION, salvar_localizacao))
app.add_handler(CommandHandler("addcontato", add_contato))
app.add_handler(MessageHandler(filters.ALL, registrar_usuario))
app.add_handler(MessageHandler(filters.TEXT | filters.VOICE, responder))

print("Bot rodando...")
criar_tabelas()
app.run_polling()