import time
import json
import requests
from datetime import datetime
import pytz

# =============================
# CONFIGURAÇÕES
# =============================

API_KEY = "COLOQUE_SUA_API"  # Ex: sua API da plataforma de sinais
CHAT_ID = "COLOQUE_SEU_CHAT_ID"  # Ex: Telegram, Discord, etc.
WEBHOOK_URL = "COLOQUE_O_WEBHOOK"  # Ex: Webhook do Telegram/Discord

# =============================
# FUNÇÃO PARA ENVIAR O SINAL
# =============================
def enviar_sinal(mensagem):
    payload = {
        "content": mensagem
    }
    requests.post(WEBHOOK_URL, data=payload)

# =============================
# LOOP PRINCIPAL DO ROBÔ
# =============================
def monitorar():
    print("BOT DE SINAIS ONLINE...")

    while True:
        try:
            # Exemplo de API fictícia (vou substituir pela real quando você me der)
            url = f"https://minhaapi.com/sinais?key={API_KEY}"
            resposta = requests.get(url).json()

            sinal = resposta["sinal"]
            par = resposta["par"]
            horario = resposta["horario"]
            direcao = resposta["direcao"]

            mensagem = f"""
🚨 NOVO SINAL ENCONTRADO 🚨

📌 Par: {par}
📈 Direção: {direcao}
⏰ Horário: {horario}

⚙️ Executado automaticamente pelo robô
            """

            enviar_sinal(mensagem)
            print("Sinal enviado:", mensagem)

        except Exception as e:
            print("Erro:", e)

        time.sleep(3)


monitorar()
