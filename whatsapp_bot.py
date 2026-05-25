from flask import Flask, request
from twilio.twiml.messaging_response import MessagingResponse
import gspread
from google.oauth2.service_account import Credentials
from datetime import datetime
import re

app = Flask(__name__)

SCOPES = [
    "https://www.googleapis.com/auth/spreadsheets",
    "https://www.googleapis.com/auth/drive"
]

import os
import json

creds_dict = json.loads(os.environ["GOOGLE_CREDS"])

creds = Credentials.from_service_account_info(
    creds_dict,
    scopes=SCOPES
)

client = gspread.authorize(creds)

SHEET_NAME = "Registro de Gastos"
sheet = client.open(SHEET_NAME).sheet1


def detectar_categoria(texto):

    texto = texto.lower()

    if "uber" in texto or "nafta" in texto:
        return "Transporte"

    if "super" in texto or "jumbo" in texto:
        return "Supermercado"

    if "sushi" in texto or "cena" in texto:
        return "Comida"

    return "Otros"

def detectar_medio_pago(texto):
    texto = texto.lower()

    if "efectivo" in texto:
        return "Efectivo"
    if "credito" in texto or "crédito" in texto:
        return "Crédito"
    if "debito" in texto or "débito" in texto:
        return "Débito"
    if "mercado pago" in texto or "mp" in texto:
        return "Mercado Pago"
    if "transferencia" in texto or "transferí" in texto or "transferi" in texto:
        return "Transferencia"

    return "Sin especificar"

@app.route("/whatsapp", methods=["POST"])
def whatsapp():

    mensaje = request.values.get("Body", "")

    numeros = re.findall(r'\d+', mensaje)

    if not numeros:
        respuesta = "No encontré un monto."
    else:

        monto = numeros[-1]

        descripcion = mensaje.replace(monto, "").strip()

        categoria = detectar_categoria(descripcion)
        medio_pago = detectar_medio_pago(descripcion)
        fecha = datetime.now().strftime("%Y-%m-%d")

        sheet.append_row([
    fecha,
    categoria,
    descripcion,
    medio_pago,
    monto,
    "ARS"
])

        respuesta = f"Gasto registrado ✅\n{descripcion}\n${monto}\nCategoria: {categoria}"

    resp = MessagingResponse()
    resp.message(respuesta)

    return str(resp)


import os

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)