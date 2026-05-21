import smtplib
import logging
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from datetime import datetime
from configs import EMAIL_REMETENTE, EMAIL_SENHA_APP, EMAIL_DESTINATARIOS


def enviar_alerta(valor_anterior: int, valor_atual: int, tipo: str = "critico"):
    """
    Manda email em formato HTML o alerta de aumento
    """

    agora     = datetime.now().strftime("%d/%m/%Y às %H:%M:%S")
    diferenca = valor_atual - valor_anterior

    if tipo == "alerta":
        rotulo      = "ALERTA"
        titulo      = "⚠️ Alerta de Usinas em Estado de Alerta — SolarZ"
        cor_fundo   = "#faad14"
        cor_borda   = "#ffe58f"
        cor_celula  = "#fffbe6"
        cor_texto   = "#d48806"
    else:
        rotulo      = "CRÍTICO"
        titulo      = "⚠️ Alerta de Usinas Críticas — SolarZ"
        cor_fundo   = "#ff4d4f"
        cor_borda   = "#ffa39e"
        cor_celula  = "#fff1f0"
        cor_texto   = "#cf1322"

    assunto = f"⚠️ ALERTA SolarZ — Usinas {rotulo}: {valor_anterior} → {valor_atual}"

    corpo_html = f"""
    <html>
    <body style="font-family:Arial,sans-serif;color:#333;padding:20px;">

      <div style="background:{cor_fundo};padding:16px;border-radius:8px;margin-bottom:20px;">
        <h2 style="color:white;margin:0;">{titulo}</h2>
      </div>

      <p>O número de usinas em estado <strong>{rotulo}</strong> aumentou:</p>

      <table style="border-collapse:collapse;width:100%;max-width:380px;margin-bottom:24px;">
        <tr style="background:{cor_celula};">
          <td style="padding:10px;border:1px solid {cor_borda};width:50%"><strong>Antes</strong></td>
          <td style="padding:10px;border:1px solid {cor_borda};font-size:1.5em;color:{cor_texto}">{valor_anterior}</td>
        </tr>
        <tr style="background:{cor_celula};">
          <td style="padding:10px;border:1px solid {cor_borda}"><strong>Agora</strong></td>
          <td style="padding:10px;border:1px solid {cor_borda};font-size:1.5em;color:{cor_texto}"><strong>{valor_atual}</strong></td>
        </tr>
        <tr>
          <td style="padding:10px;border:1px solid #d9d9d9"><strong>Aumento</strong></td>
          <td style="padding:10px;border:1px solid #d9d9d9;color:{cor_texto}">+{diferenca} usina(s)</td>
        </tr>
        <tr>
          <td style="padding:10px;border:1px solid #d9d9d9"><strong>Detectado em</strong></td>
          <td style="padding:10px;border:1px solid #d9d9d9">{agora}</td>
        </tr>
      </table>

      <a href="https://app.solarz.com.br/integrador/dashboard/v3"
         style="background:#1890ff;color:white;padding:10px 22px;
                border-radius:6px;text-decoration:none;font-weight:bold;">
        Acessar Painel SolarZ
      </a>

      <p style="color:#aaa;font-size:0.8em;margin-top:30px;">
        Mensagem automática — Monitor de Usinas
      </p>
    </body>
    </html>
    """

    try:
        msg = MIMEMultipart("alternative")
        msg["Subject"] = assunto
        msg["From"]    = EMAIL_REMETENTE
        msg["To"]      = ", ".join(EMAIL_DESTINATARIOS)
        msg.attach(MIMEText(corpo_html, "html", "utf-8"))

        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as servidor:
            servidor.login(EMAIL_REMETENTE, EMAIL_SENHA_APP)
            servidor.sendmail(EMAIL_REMETENTE, EMAIL_DESTINATARIOS, msg.as_string())

        logging.info(f"✅ Email enviado para: {EMAIL_DESTINATARIOS}")

    except Exception as e:
        logging.error(f"❌ Falha ao enviar email: {e}")
