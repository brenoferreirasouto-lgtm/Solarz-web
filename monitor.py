import logging
import time
from datetime import datetime
from configs import INTERVALO_VERIFICACAO, ARQUIVO_LOG
from scraper import coletar_criticos
from estado import ler_estado, salvar_estado
from notificador import enviar_alerta


# Salvando o log
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    datefmt="%d/%m/%Y %H:%M:%S",
    handlers=[
        logging.FileHandler(ARQUIVO_LOG, encoding="utf-8"),
        logging.StreamHandler()
    ]
)


def verificar_uma_vez():
    logging.info("─" * 45)
    logging.info("Iniciando verificação...")

    # valores atuais
    valor_atual, alerta_atual = coletar_criticos()

    if valor_atual == -1:
        logging.error("Falha na coleta. Ciclo ignorado.")
        return

    #estado anterior
    estado         = ler_estado()
    ultimo_critico = estado["ultimo_critico"]
    ultimo_alerta  = estado["ultimo_alerta"]

    # Primeira execução
    if ultimo_critico is None:
        logging.info(
            f"Primeira execução. Valores iniciais — Crítico: {valor_atual} | "
            f"Alerta: {alerta_atual}. Nenhum email enviado."
        )
        salvar_estado(valor_atual, alerta_atual)
        return

    # Compara usinas em estado crítico
    if valor_atual > ultimo_critico:
        logging.warning(f"🚨 Aumento de estado crítico! Críticos: {ultimo_critico} → {valor_atual}")
        enviar_alerta(ultimo_critico, valor_atual, tipo="critico")
    else:
        logging.info(f"Sem aumento de usinas em estado crítico: {valor_atual} (anterior: {ultimo_critico})")

    # Compara usinas em alerta
    if ultimo_alerta is None:
        logging.info(f"Valor inicial de usinas em alerta alerta registrado: {alerta_atual}.")
    elif alerta_atual > ultimo_alerta:
        logging.warning(f"⚠️ Aumento de usinas em alerta! Alertas: {ultimo_alerta} → {alerta_atual}")
        enviar_alerta(ultimo_alerta, alerta_atual, tipo="alerta")
    else:
        logging.info(f"Sem aumento de usinas em alerta: {alerta_atual} (anterior: {ultimo_alerta})")

    # 5. Salva sempre
    salvar_estado(valor_atual, alerta_atual)


def main():
    logging.info("🟢 Monitor iniciado.")
    logging.info(f"Intervalo: {INTERVALO_VERIFICACAO}s ({INTERVALO_VERIFICACAO // 60} min)")

    while True:
        try:
            verificar_uma_vez()
        except Exception as e:
            logging.error(f"Erro inesperado: {e}")

        logging.info(f"Aguardando {INTERVALO_VERIFICACAO}s até a próxima verificação...")
        time.sleep(INTERVALO_VERIFICACAO)


if __name__ == "__main__":
    main()
