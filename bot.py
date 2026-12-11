import os
import subprocess
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters

async def start(update, context):
    await update.message.reply_text('¡Hola! Envíame un link de YouTube y te enviaré el audio.')

async def download(update, context):
    url = update.message.text
    await update.message.reply_text('Descargando...')
    # yt-dlp descarga directo a mp3, muy eficiente
    subprocess.run(["yt-dlp", "-x", "--audio-format", "mp3", "-o", "musica.mp3", url])
    await update.message.reply_audio(audio=open('musica.mp3', 'rb'))
    os.remove('musica.mp3')

if __name__ == '__main__':
    token = "9250591440:AAE772I-oX75IEVlD_ZLnamICKgwjYPJsac"
    app = ApplicationBuilder().token(token).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & (~filters.COMMAND), download))
    app.run_polling()
