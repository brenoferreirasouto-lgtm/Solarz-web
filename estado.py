import json
import os
from datetime import datetime
from configs import ARQUIVO_ESTADO


def ler_estado() -> dict:
    """
    Lê o último estado salvo.
    Na primeira execução (arquivo não existe), retorna None nos valores.
    """
    if not os.path.exists(ARQUIVO_ESTADO):
        return {
            "ultimo_critico": None,
            "ultimo_alerta": None,
            "ultima_verificacao": None
        }
    with open(ARQUIVO_ESTADO, "r", encoding="utf-8") as f:
        estado = json.load(f)
    # Retrocompatibilidade: garante a chave 'ultimo_alerta'
    estado.setdefault("ultimo_alerta", None)
    return estado


def salvar_estado(valor_critico: int, valor_alerta: int):
    """Persiste os valores atuais e o timestamp."""
    estado = {
        "ultimo_critico": valor_critico,
        "ultimo_alerta": valor_alerta,
        "ultima_verificacao": datetime.now().strftime("%Y-%m-%dT%H:%M:%S")
    }
    with open(ARQUIVO_ESTADO, "w", encoding="utf-8") as f:
        json.dump(estado, f, indent=2, ensure_ascii=False)
