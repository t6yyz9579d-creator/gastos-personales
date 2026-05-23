import pandas as pd
import streamlit as st

st.title("Agente para consultar Google Sheets")

sheet_url = st.text_input("Pegá el link de tu Google Sheet")

pregunta = st.text_area("¿Qué querés preguntarle al archivo?")

def convertir_link_google_sheet(url):
    sheet_id = url.split("/d/")[1].split("/")[0]
    return f"https://docs.google.com/spreadsheets/d/{sheet_id}/export?format=xlsx"

if st.button("Consultar"):
    if not sheet_url:
        st.error("Pegá el link del Google Sheet.")
    elif not pregunta:
        st.error("Escribí una pregunta.")
    else:
        try:
            excel_url = convertir_link_google_sheet(sheet_url)

            hojas = pd.read_excel(excel_url, sheet_name=None)

            resumen = ""

            for nombre_hoja, df in hojas.items():
                resumen += f"\n\nHoja: {nombre_hoja}\n"
                resumen += f"Columnas: {list(df.columns)}\n"
                resumen += f"Primeras filas:\n{df.head(20).to_string()}\n"

            st.subheader("Resumen leído del archivo")
            st.text(resumen)

            st.subheader("Tu pregunta")
            st.write(pregunta)

            st.info("En esta primera versión, el sistema lee el Google Sheet. Después le agregamos IA para responder automáticamente.")

        except Exception as e:
            st.error(f"Ocurrió un error: {e}")