import os
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters
import subprocess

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
    status_msg = await update.message.reply_text('Descargando...')
    
    try:
        # Descargamos el mejor audio disponible sin convertir (sin ffmpeg)
        subprocess.run(["yt-dlp", "-f", "bestaudio", "-o", "musica.webm", url], check=True)
        
        await update.message.reply_audio(audio=open('musica.webm', 'rb'))
        os.remove('musica.webm')
        await context.bot.delete_message(chat_id=update.effective_chat.id, message_id=status_msg.message_id)
    except Exception as e:
        await update.message.reply_text(f'Error: {str(e)}')

if __name__ == '__main__':
    threading.Thread(target=run_server, daemon=True).start()
    token = "9250591440:AAE772I-oX75IEVlD_ZLnamICKgwjYPJsac"
    app = ApplicationBuilder().token(token).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & (~filters.COMMAND), download))
    app.run_polling()
