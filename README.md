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