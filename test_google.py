import gspread
from google.oauth2.service_account import Credentials

SCOPES = [
    "https://www.googleapis.com/auth/spreadsheets",
    "https://www.googleapis.com/auth/drive"
]

creds = Credentials.from_service_account_file(
    "credenciales.json",
    scopes=SCOPES
)

client = gspread.authorize(creds)

sheet = client.open("Registro de Gastos").sheet1

sheet.append_row([
    "TEST",
    "Prueba",
    "Conexión Google",
    "WhatsApp",
    "100",
    "ARS",
    ""
])

print("Funcionó: se agregó una fila en Google Sheets")