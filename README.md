# ☀️ Milo 07:00 — AI Daily Self-Esteem & Focus Coach

![Status](https://img.shields.io/badge/Status-Em%20Produ%C3%A7%C3%A3o-2a9d8f?style=for-the-badge)
![Stack](https://img.shields.io/badge/Stack-Python%20%7C%20Gemini%20API%20%7C%20Telegram%20%7C%20SQLite-f26419?style=for-the-badge)
![Automação](https://img.shields.io/badge/Cron-GitHub%20Actions%2007%3A00%20BRT-1b263b?style=for-the-badge)

O **Milo** é um copiloto diário de autoestima e foco prático que une um **pipeline autônomo em Python** (com disparos pontuais às 07:00 via Telegram) a uma **interface web interativa (PWA)** com avatar animado e registro de micro-vitórias.

🔗 **Acesse o Painel Interativo ao Vivo:** [engdalevedove.github.io/Milo-AI-Daily-Coach](https://engdalevedove.github.io/Milo-AI-Daily-Coach/)

---

## 🏗️ Arquitetura da Solução

```mermaid
flowchart LR
    A[GitHub Actions Cron: 07:00 BRT] --> B[milo_bot.py]
    B --> C{Gemini 2.5 Flash API}
    C -->|Sucesso| D[Mensagem Matinal Personalizada]
    C -->|Falha / Offline| E[Fallback Empático Local]
    D & E --> F[Persistência SQLite: milo_history.db]
    D & E --> G[Push Notification no Telegram]
    G --> H[Painel Web PWA: Cofre de Micro-Vitórias]
```

### Pilares Técnicos Implementados:
1. **Agendamento Autônomo na Nuvem (`07:00 BRT`):** Workflow via GitHub Actions (`cron: "0 10 * * *"`) que acorda o pipeline diariamente sem necessidade de servidor dedicado, persistindo o histórico em SQLite (`milo_history.db`) no próprio repositório.
2. **IA Generativa com Resiliência (Fallback Determinístico):** Integração com a API do **Google Gemini (`gemini-2.5-flash`)** para gerar check-ins matinais sem clichês vazios, com fallback local automático caso a API esteja indisponível ou sem chave configurada.
3. **Interface Web Interativa (`index.html`):** Mascote animado em CSS/SVG com expressões reativas ao humor selecionado (*Confiante*, *Tranquila*, *Bateria Baixa*, *Insegura*), tema adaptativo dia/noite e **Cofre de Micro-Vitórias** persistido no navegador (`LocalStorage`).
4. **Guarda-corpo Ético (Safety Guardrail):** Detecção local de gatilhos de crise emocional grave com bloqueio de respostas genéricas e encaminhamento imediato para o **CVV (188)**.

---

## 📂 Estrutura do Repositório

```text
Milo-AI-Daily-Coach/
├── .github/
│   └── workflows/
│       └── milo_07h.yml      # Agendamento diário às 07:00 (Horário de Brasília)
├── index.html                # Interface PWA com avatar animado e Cofre de Micro-Vitórias
├── milo_bot.py               # Pipeline Python (Gemini API + Telegram + SQLite)
├── milo_history.db           # Banco relacional SQLite com o log de check-ins
└── README.md                 # Documentação do projeto
```

## 🚀 Como Configurar e Executar

1. **Painel Web (Local ou GitHub Pages)**  
Abra o arquivo `index.html` diretamente em qualquer navegador moderno ou publique via **GitHub Pages** (`Settings > Pages > Branch: main`). No iPhone/Android, basta usar **"Adicionar à Tela de Início"** para instalar como aplicativo.

2. **Bot Matinal no Telegram (`milo_bot.py`)**  
Configure as seguintes variáveis de ambiente (ou *Repository Secrets* no GitHub Actions):
- `TELEGRAM_BOT_TOKEN`: Token do seu bot gerado pelo `@BotFather`.
- `TELEGRAM_CHAT_ID`: ID do seu chat no Telegram.
- `GEMINI_API_KEY` *(opcional)*: Chave da API do Google AI Studio.

Para testar localmente:
```bash
pip install requests
python milo_bot.py
```

## 👩‍💻 Autora
Tatiani Cristina Dalevedove — Engenheira de Produção & Cientista de Dados

LinkedIn | GitHub