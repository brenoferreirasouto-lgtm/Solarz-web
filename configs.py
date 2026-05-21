import os
from typing import Optional
from dotenv import load_dotenv

load_dotenv()


def _get_env(nome: str, padrao: Optional[str] = None, obrigatorio: bool = True) -> str:
    valor = os.getenv(nome, padrao)
    if obrigatorio and not valor:
        raise RuntimeError(
            f"Variável de ambiente '{nome}' não definida. "
            f"Configure-a no arquivo .env (veja .env.example)."
        )
    return valor

# CREDENCIAIS DO PORTAL SOLARZ
EMAIL = _get_env("SOLARZ_EMAIL")
SENHA = _get_env("SOLARZ_SENHA")

# Configurações do email (NOTIFICAÇÃO)
# Conta Gmail que vai ENVIAR o alerta
EMAIL_REMETENTE = _get_env("EMAIL_REMETENTE")

# Senha de App do Gmail
EMAIL_SENHA_APP = _get_env("EMAIL_SENHA_APP")

# Quem vai RECEBER o alerta (lista separada por vírgula no .env)
EMAIL_DESTINATARIOS = [
    e.strip() for e in _get_env("EMAIL_DESTINATARIOS").split(",") if e.strip()
]
# Configs do monitor
# Intervalo entre verificações (em segundos)
INTERVALO_VERIFICACAO = int(os.getenv("INTERVALO_VERIFICACAO", "300"))  # 5 minutos

# Arquivos gerados automaticamente
ARQUIVO_ESTADO = os.getenv("ARQUIVO_ESTADO", "estado.json")
ARQUIVO_LOG    = os.getenv("ARQUIVO_LOG", "monitor.log")
