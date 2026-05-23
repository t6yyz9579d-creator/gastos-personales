import streamlit as st
import gspread
from google.oauth2.service_account import Credentials
from datetime import date

PASSWORD = "TuClaveSegura123"

password = st.text_input("Contraseña", type="password")

if password != PASSWORD:
    st.stop()

st.title("Registro de gastos en Google Sheets")

SCOPES = [
    "https://www.googleapis.com/auth/spreadsheets",
    "https://www.googleapis.com/auth/drive"
]

creds = Credentials.from_service_account_info(
    st.secrets["gcp_service_account"],
    scopes=SCOPES
)

client = gspread.authorize(creds)

SHEET_NAME = "Registro de Gastos"
sheet = client.open(SHEET_NAME).sheet1

categorias = [
    "Supermercado", "Transporte", "Nafta", "Comida", "Salidas",
    "Servicios", "Alquiler", "Salud", "Ropa", "Viajes", "Trabajo", "Otros"
]

medios_pago = [
    "Efectivo", "Débito", "Crédito", "Transferencia", "Mercado Pago", "Otro"
]

fecha = st.date_input("Fecha", value=date.today())
categoria = st.selectbox("Categoría", categorias)
descripcion = st.text_input("Descripción")
medio_pago = st.selectbox("Medio de pago", medios_pago)
monto = st.number_input("Monto", min_value=0.0, step=100.0)
moneda = st.selectbox("Moneda", ["ARS", "USD"])
comentario = st.text_area("Comentario opcional")

if st.button("Guardar gasto"):
    sheet.append_row([
        str(fecha),
        categoria,
        descripcion,
        medio_pago,
        monto,
        moneda,
        comentario
    ])

    st.success("Gasto guardado correctamente en Google Sheets.")

st.subheader("Últimos gastos cargados")

datos = sheet.get_all_records()

if datos:
    st.dataframe(datos)
else:
    st.info("Todavía no hay gastos cargados.")