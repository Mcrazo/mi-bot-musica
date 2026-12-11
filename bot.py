import os
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters
import yt_dlp
import subprocess

# Servidor web para "engañar" a Render
class SimpleHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"Bot is alive")

def run_server():
    port = int(os.environ.get("PORT", 8080))
    server = HTTPServer(('0.0.0.0', port), SimpleHandler)
    server.serve_forever()

async def start(update, context):
    await update.message.reply_text('¡Hola! Envíame un link de YouTube.')

async def download(update, context):
    url = update.message.text
    await update.message.reply_text('Descargando...')
    subprocess.run(["yt-dlp", "-x", "--audio-format", "mp3", "-o", "musica.mp3", url])
    await update.message.reply_audio(audio=open('musica.mp3', 'rb'))
    os.remove('musica.mp3')

if __name__ == '__main__':
    # Arrancamos el servidor web en un hilo separado
    threading.Thread(target=run_server, daemon=True).start()
    
    # Arrancamos el bot
    app = ApplicationBuilder().token("9250591440:AAE772I-oX75IEVlD_ZLnamICKgwjYPJsac").build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & (~filters.COMMAND), download))
    app.run_polling()
