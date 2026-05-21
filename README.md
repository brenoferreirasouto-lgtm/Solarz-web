# Monitor de Usinas — SolarZ

Monitor automatizado para acompanhar o painel da SolarZ e enviar alertas por email quando houver aumento na quantidade de usinas em estado **Crítico** ou **Alerta**.

O projeto usa Selenium para acessar o dashboard da SolarZ, salva o último estado coletado em arquivo local e envia notificações por Gmail quando os valores aumentam.

## Estrutura do projeto

```text
monitor_usinas/
├── configs.py        # Carrega configurações e segredos via variáveis de ambiente
├── scraper.py        # Acessa o painel SolarZ com Selenium e coleta os contadores
├── estado.py         # Lê e grava o último estado monitorado
├── notificador.py    # Envia emails HTML de alerta via Gmail
├── monitor.py        # Orquestrador principal do monitor
├── .env.example      # Modelo das variáveis de ambiente necessárias
├── pyproject.toml    # Metadados e dependências do projeto
├── uv.lock           # Lockfile do uv, se usado para instalar dependências
├── estado.json       # Gerado automaticamente em runtime
└── monitor.log       # Gerado automaticamente em runtime
```

## Requisitos

- Python 3.9 ou superior
- Google Chrome instalado
- ChromeDriver compatível com a versão do Chrome e disponível no `PATH`
- Conta Gmail com Senha de App para envio dos alertas
- Acesso válido ao portal SolarZ

## Configuração

### 1. Instale as dependências

Com `uv`:

```bash
uv sync
```

Ou com `pip`:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e .
```

### 2. Crie o arquivo `.env`

Copie o modelo:

```bash
cp .env.example .env
```

Depois preencha o `.env` com seus dados:

```env
SOLARZ_EMAIL=seu-email@exemplo.com
SOLARZ_SENHA=sua-senha

EMAIL_REMETENTE=seu-email@gmail.com
EMAIL_SENHA_APP=xxxx xxxx xxxx xxxx
EMAIL_DESTINATARIOS=destinatario1@gmail.com,destinatario2@gmail.com

INTERVALO_VERIFICACAO=300
ARQUIVO_ESTADO=estado.json
ARQUIVO_LOG=monitor.log
```

As variáveis `INTERVALO_VERIFICACAO`, `ARQUIVO_ESTADO` e `ARQUIVO_LOG` são opcionais. Se não forem definidas, o monitor usa os valores padrão acima.

### 3. Gere a Senha de App do Gmail

1. Acesse `https://myaccount.google.com/security`
2. Ative a verificação em duas etapas, se ainda não estiver ativa
3. Vá em **Senhas de app**
4. Gere uma senha para o envio de email
5. Use essa senha em `EMAIL_SENHA_APP`

Não use sua senha normal do Gmail no `.env`.

## Como rodar

Com `uv`:

```bash
uv run python monitor.py
```

Ou com o ambiente virtual ativado:

```bash
python monitor.py
```

O monitor fica em execução contínua. A cada ciclo ele:

1. Acessa o dashboard da SolarZ
2. Coleta a quantidade de usinas em estado Crítico e Alerta
3. Compara os valores com o último estado salvo
4. Envia email se algum contador aumentar
5. Atualiza o `estado.json`
6. Registra logs em `monitor.log`

## Comportamento esperado

| Situação | Ação |
| --- | --- |
| Primeira execução | Salva os valores iniciais e não envia alerta |
| Críticos aumentaram | Envia email de alerta crítico e atualiza o estado |
| Alertas aumentaram | Envia email de alerta e atualiza o estado |
| Valores iguais ou menores | Não envia email e apenas atualiza o estado |
| Falha na coleta via Selenium | Registra o erro no log e ignora o ciclo |
| Falha no envio de email | Registra o erro no log e continua monitorando |

## Arquivos sensíveis e gerados

O arquivo `.env` contém credenciais e não deve ser versionado.

Também não é recomendado versionar arquivos gerados em runtime, como:

- `estado.json`
- `monitor.log`
- `.venv/`
- `__pycache__/`

Antes de publicar o projeto, confirme que esses arquivos estão no `.gitignore`.

## Observações

- O scraper depende da estrutura atual do dashboard da SolarZ. Se o HTML do painel mudar, os seletores em `scraper.py` podem precisar de ajuste.
- O navegador roda em modo headless, ou seja, sem abrir janela visual.
- O envio de email usa SMTP SSL do Gmail na porta 465.
