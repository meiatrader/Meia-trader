import os
import logging
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

logging.basicConfig(
    format="%(asctime)s %(levelname)s %(name)s: %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger("meia-trader")

BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")

WELCOME = (
    "🤖 MEIA TRADER\n\n"
    "Estou conectado ao Telegram, mas ainda estou em modo de preparação.\n"
    "A fonte de cotações e o motor de análise ainda não foram conectados; "
    "por isso, não envio CALL/PUT nem invento sinais.\n\n"
    "Comandos:\n"
    "/status — situação do sistema\n"
    "/ajuda — como funciona"
)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.effective_message.reply_text(WELCOME)

async def ajuda(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.effective_message.reply_text(
        "O MEIA TRADER está sendo construído para análise demonstrativa de candles M1 "
        "e avaliação de operações hipotéticas com duração de 1 minuto.\n\n"
        "Ele não executa operações e não garante resultados. "
        "Antes de qualquer sinal, precisamos conectar uma fonte de dados confiável "
        "e validar a estratégia com histórico e testes em tempo real."
    )

async def status(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.effective_message.reply_text(
        "🟡 Bot do Telegram: conectado\n"
        "📊 Fonte de cotações: não conectada\n"
        "🧠 Motor de análise: em desenvolvimento\n"
        "🧪 Modo: preparação / sem sinais reais"
    )

def main() -> None:
    if not BOT_TOKEN:
        raise RuntimeError("Defina a variável de ambiente TELEGRAM_BOT_TOKEN.")
    app = Application.builder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("ajuda", ajuda))
    app.add_handler(CommandHandler("status", status))
    logger.info("MEIA TRADER iniciado.")
    app.run_polling(allowed_updates=Update.ALL_TYPES)

if __name__ == "__main__":
    main()
