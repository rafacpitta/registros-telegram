import logging
import re
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ContextTypes, filters
import gspread
from oauth2client.service_account import ServiceAccountCredentials

# Configuração do Google Sheets
scope = ["https://spreadsheets.google.com/feeds", "https://www.googleapis.com/auth/drive"]
creds = ServiceAccountCredentials.from_json_keyfile_name('credenciais.json', scope)
client = gspread.authorize(creds)
sheet = client.open("Registros Telegram").sheet1

# Configuração de logging
logging.basicConfig(format='%(asctime)s - %(name)s - %(levelname)s - %(message)s', level=logging.INFO)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Olá! Envie a mensagem no formato: H:MM XXXX ou HH:MM XXXX\n"
        "Exemplos: 8:30 1200 ou 08:30 1200"
    )

async def registrar(update: Update, context: ContextTypes.DEFAULT_TYPE):
    msg = update.message.text.strip()
    # Regex para capturar horário (H:MM ou HH:MM) e volume
    match = re.match(r'^(\d{1,2}:\d{2})\s+(\d+)$', msg)
    if match:
        horario = match.group(1)
        volume = match.group(2)
        sheet.append_row([horario, volume])
        await update.message.reply_text(f"Registro salvo! Horário: {horario}, Volume: {volume}")
    else:
        await update.message.reply_text(
            "Formato inválido. Envie no formato: H:MM XXXX ou HH:MM XXXX\n"
            "Exemplos: 8:30 1200 ou 08:30 1200"
        )

if __name__ == '__main__':
    # Substitua 'SEU_TOKEN_AQUI' pelo token do seu bot
    app = ApplicationBuilder().token('8043935938:AAGWbNI0GdnIOYlkB49xy3UZMka4_f_1AXs').build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, registrar))
    app.run_polling()