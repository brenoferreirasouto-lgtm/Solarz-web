from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from configs import EMAIL, SENHA
import logging
import time


def coletar_criticos() -> tuple:
    """
    Faz login no portal SolarZ, entra no iframe do dashboard
    e retorna uma tupla (criticos, alertas):
    CRÍTICO (índice 5)
    ALERTA (índice 4)
    Retorna (-1, -1) em caso de qualquer falha.
    """
    driver = None
    try:
        # Roda sem abrir janela (headless) 
        opcoes = Options()
        opcoes.add_argument("--headless")
        opcoes.add_argument("--no-sandbox")
        opcoes.add_argument("--disable-dev-shm-usage")
        opcoes.add_argument("--window-size=1920,1080")

        driver = webdriver.Chrome(options=opcoes)

        # Abre a página 
        driver.get("https://app.solarz.com.br/integrador/dashboard/v3")
        driver.maximize_window()

        # Login 
        WebDriverWait(driver, 15).until(
            EC.presence_of_element_located((By.ID, "username"))
        )
        email_field = driver.find_element(By.ID, "username")
        email_field.send_keys(EMAIL)

        senha_field = driver.find_element(By.ID, "password")
        senha_field.send_keys(SENHA)

        botao = driver.find_element(By.CLASS_NAME, "btnEntrar")
        botao.click()

        # Espera carregar o dashboard 
        time.sleep(10)

        # Entra no iframe 
        iframe = driver.find_element(By.TAG_NAME, "iframe")
        driver.switch_to.frame(iframe)
        logging.info("Entrou no iframe.")

        # Aguarda os contadores aparecerem 
        WebDriverWait(driver, 15).until(
            EC.presence_of_all_elements_located((
                By.CSS_SELECTOR,
                "span.ant-scroll-number-only-unit.current"
            ))
        )

        elementos = driver.find_elements(
            By.CSS_SELECTOR,
            "span.ant-scroll-number-only-unit.current"
        )

        # Índice 5 = Crítico, Índice 4 =  alerta
        valor_critico = elementos[5].text.strip()
        criticos = int(valor_critico) if valor_critico.isdigit() else 0

        valor_alerta = elementos[4].text.strip()
        alertas = int(valor_alerta) if valor_alerta.isdigit() else 0

        logging.info(f"Coletado — Crítico: {criticos} | Alerta: {alertas}")
        return criticos, alertas

    except Exception as e:
        logging.error(f"Erro no scraper: {e}")
        return -1, -1

    finally:
        if driver:
            driver.quit()
