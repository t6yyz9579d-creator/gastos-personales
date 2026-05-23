import os
import pandas as pd
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

archivo_excel = "archivo.xlsx"

hojas = pd.read_excel(archivo_excel, sheet_name=None)

resumen_excel = ""

for nombre_hoja, df in hojas.items():
    resumen_excel += f"\n\nHoja: {nombre_hoja}\n"
    resumen_excel += f"Columnas: {list(df.columns)}\n"
    resumen_excel += f"Primeras filas:\n{df.head(10).to_string()}\n"

pregunta = input("¿Qué querés preguntarle al Excel? ")

respuesta = client.responses.create(
    model="gpt-5.5",
    input=f"""
Sos un analista experto en Excel.

Este es el contenido resumido del archivo:

{resumen_excel}

Pregunta del usuario:
{pregunta}

Respondé en español de forma clara y práctica.
"""
)

print("\nRespuesta:\n")
print(respuesta.output_text)
