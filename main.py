import telebot
from telethon import TelegramClient, events
import os, threading, time, re
from flask import Flask
from config import *

# Servidor para o Render ficar Online
app = Flask(__name__)
@app.route('/')
def home(): return "ICEBET FOREX ONLINE", 200

bot = telebot.TeleBot(TOKEN_FOREX)
client = TelegramClient('sessao_forex', API_ID, API_HASH)

def blindagem_forex(texto):
    if not texto: return ""
    # Remove links, arrobas e termos de "Live/Ao vivo"
    texto = re.sub(r'http\S+|t\.me/\S+|@\S+|bit\.ly\S+|https\S+', '', texto)
    termos = ["live", "stream", "ao vivo", "entrada agora", "join us", "ironbet"]
    for t in termos:
        texto = re.compile(re.escape(t), re.IGNORECASE).sub("", texto)
    
    return f"❄️ **ICEBET FOREX STRATEGY**\n\n{texto.strip()}"

@client.on(events.NewMessage(chats=FONTES_FOREX))
async def forex_handler(event):
    print("💹 Sinal de Forex detectado nas fontes!")
    
    # Delay de Segurança de 20 segundos
    time.sleep(20)
    
    try:
        msg_limpa = blindagem_forex(event.raw_text)
        
        if event.photo:
            path = await event.download_media()
            with open(path, 'rb') as f:
                bot.send_photo(DESTINO_FOREX, f, caption=msg_limpa, parse_mode="Markdown")
            os.remove(path)
        else:
            bot.send_message(DESTINO_FOREX, msg_limpa, parse_mode="Markdown")
        print("✅ Sinal espelhado com sucesso!")
    except Exception as e:
        print(f"❌ Erro: {e}")

if __name__ == "__main__":
    threading.Thread(target=lambda: app.run(host='0.0.0.0', port=int(os.environ.get("PORT", 10000))), daemon=True).start()
    print("🚀 BOT FOREX EM CASCATA ATIVADO!")
    client.start()
    client.run_until_disconnected()