import streamlit as st
import pandas as pd
from datetime import date
import os

ARCHIVO = "gastos.xlsx"

st.title("Registro de gastos personales")

categorias = [
    "Supermercado",
    "Transporte",
    "Nafta",
    "Comida",
    "Salidas",
    "Servicios",
    "Alquiler",
    "Salud",
    "Ropa",
    "Viajes",
    "Trabajo",
    "Otros"
]

medios_pago = [
    "Efectivo",
    "Débito",
    "Crédito",
    "Transferencia",
    "Mercado Pago",
    "Otro"
]

st.subheader("Cargar nuevo gasto")

fecha = st.date_input("Fecha", value=date.today())
categoria = st.selectbox("Categoría", categorias)
descripcion = st.text_input("Descripción")
medio_pago = st.selectbox("Medio de pago", medios_pago)
monto = st.number_input("Monto", min_value=0.0, step=100.0)
moneda = st.selectbox("Moneda", ["ARS", "USD"])
comentario = st.text_area("Comentario opcional")

if st.button("Guardar gasto"):
    nuevo_gasto = {
        "Fecha": fecha,
        "Categoría": categoria,
        "Descripción": descripcion,
        "Medio de pago": medio_pago,
        "Monto": monto,
        "Moneda": moneda,
        "Comentario": comentario
    }

    if os.path.exists(ARCHIVO):
        df = pd.read_excel(ARCHIVO)
        df = pd.concat([df, pd.DataFrame([nuevo_gasto])], ignore_index=True)
    else:
        df = pd.DataFrame([nuevo_gasto])

    df.to_excel(ARCHIVO, index=False)

    st.success("Gasto guardado correctamente.")

st.subheader("Gastos registrados")

if os.path.exists(ARCHIVO):
    df = pd.read_excel(ARCHIVO)
    st.dataframe(df)

    st.subheader("Resumen por categoría")

    resumen = df.groupby("Categoría")["Monto"].sum().reset_index()
    resumen = resumen.sort_values("Monto", ascending=False)

    st.dataframe(resumen)

    st.subheader("Total gastado")

    total = df["Monto"].sum()
    st.metric("Total", f"${total:,.2f}")
else:
    st.info("Todavía no hay gastos cargados.")
    