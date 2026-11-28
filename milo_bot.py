import os
import random
import sqlite3
from datetime import datetime
from zoneinfo import ZoneInfo
import requests

TELEGRAM_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
TELEGRAM_CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
DASHBOARD_URL = os.getenv(
    "MILO_DASHBOARD_URL",
    "https://engdalevedove.github.io/Milo-AI-Daily-Coach/"
)

DB_PATH = "milo_history.db"

FALLBACK_MESSAGES = [
    "Bom dia! Aqui é o Milo ☀️ São 07:00 — um capítulo novo começando agora. Sem precisar abraçar o mundo inteiro hoje: qual é o plano principal que vai te deixar orgulhosa até o fim do dia?",
    "Acordou! 🌅 O Milo já passou o café por aqui. Lembra de tudo o que você já superou até hoje. Como está sua energia nesta manhã e qual passo importante vamos dar?",
    "Bom dia, 07:00 em ponto! ✨ Você não precisa ter todas as respostas agora, só o primeiro passo. Qual é o seu foco para hoje?"
]


def init_db():
    conn = sqlite3.connect(DB_PATH)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS checkins_matinais (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            data_envio TEXT NOT NULL,
            mensagem TEXT NOT NULL,
            origem TEXT NOT NULL
        )
    """)
    conn.commit()
    return conn


def gerar_mensagem_milo() -> tuple[str, str]:
    if not GEMINI_API_KEY:
        return random.choice(FALLBACK_MESSAGES), "fallback_local"

    prompt = (
        "Você é o Milo, um companheiro matinal acolhedor de autoestima e foco prático. "
        "Escreva uma mensagem curta de bom dia (às 07:00 da manhã) em português do Brasil, "
        "com no máximo 3 frases, sem clichês vazios, perguntando como está a energia da pessoa hoje "
        "e qual é o principal plano ou micro-passo que ela quer realizar hoje."
    )

    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent?key={GEMINI_API_KEY}"
    payload = {
        "contents": [{"parts": [{"text": prompt}]}],
        "generationConfig": {
            "thinkingConfig": {"thinkingBudget": 0},
            "maxOutputTokens": 200
        }
    }    

    try:
        resp = requests.post(url, json=payload, timeout=(10, 30))
        resp.raise_for_status()
        texto = resp.json()["candidates"][0]["content"]["parts"][0]["text"].strip()
        return texto, "gemini-2.5-flash"
    except Exception as err:
        print(f"[AVISO] Falha na API Gemini ({err}). Usando fallback local.")
        return random.choice(FALLBACK_MESSAGES), "fallback_local"


def enviar_telegram(mensagem: str):
    if not TELEGRAM_TOKEN or not TELEGRAM_CHAT_ID:
        raise RuntimeError("Variáveis TELEGRAM_BOT_TOKEN e TELEGRAM_CHAT_ID são obrigatórias.")

    texto_final = (
        f"☀️ *Milo • 07:00*\n\n"
        f"{mensagem}\n\n"
        f"👉 [Abrir meu Cofre de Micro-Vitórias]({DASHBOARD_URL})"
    )

    url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"
    payload = {
        "chat_id": TELEGRAM_CHAT_ID,
        "text": texto_final,
        "parse_mode": "Markdown",
        "disable_web_page_preview": True
    }
    resp = requests.post(url, json=payload, timeout=20)
    resp.raise_for_status()
    print("[OK] Mensagem matinal do Milo enviada com sucesso no Telegram!")


def main():
    agora_brt = datetime.now(ZoneInfo("America/Sao_Paulo")).strftime("%Y-%m-%d %H:%M:%S")
    conn = init_db()

    mensagem, origem = gerar_mensagem_milo()
    enviar_telegram(mensagem)

    conn.execute(
        "INSERT INTO checkins_matinais (data_envio, mensagem, origem) VALUES (?, ?, ?)",
        (agora_brt, mensagem, origem)
    )
    conn.commit()
    conn.close()


if __name__ == "__main__":
    main()