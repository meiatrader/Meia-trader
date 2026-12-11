# MEIA TRADER — versão inicial

Bot de Telegram em modo de preparação. Esta versão **não gera sinais de mercado**,
não executa operações e não se conecta à Quotex. Ela apenas confirma que a conexão
com o Telegram está funcionando.

## Arquivos
- `bot.py`: comandos `/start`, `/ajuda` e `/status`.
- `requirements.txt`: dependência Python.
- `render.yaml`: configuração inicial de worker na Render.

## Segurança
1. Nunca coloque o token do BotFather no código ou no GitHub.
2. Na Render, cadastre o token como variável de ambiente `TELEGRAM_BOT_TOKEN`.
3. Se o token já foi exposto, revogue-o no BotFather e gere outro.

## Execução local
```bash
pip install -r requirements.txt
export TELEGRAM_BOT_TOKEN="SEU_TOKEN"
python bot.py
```

No Windows PowerShell:
```powershell
$env:TELEGRAM_BOT_TOKEN="SEU_TOKEN"
python bot.py
```

## Próximas etapas
Antes de desenvolver sinais, precisamos escolher uma fonte de cotações com licença
e dados históricos adequados, definir regras objetivas e testar em modo simulado.
Não há integração oficial presumida com a Quotex. A hospedagem contínua na Render
pode exigir um plano pago; confirme os preços e limites atuais na página oficial.
