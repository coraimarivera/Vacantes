from fastapi import FastAPI, HTTPException
import pandas as pd
import os

app = FastAPI()

# Ruta correcta del Excel (IMPORTANTE para Render)
ruta_excel = os.path.join(os.path.dirname(__file__), "vacantes_fundos.xlsx")
df = pd.read_excel(ruta_excel)


@app.get("/")
def home():
    return {"mensaje": "API de vacantes funcionando correctamente"}


@app.get("/vacantes")
def consultar_vacantes(fundo: int):

    resultado = df[df["Numero Fundo"] == fundo]

    if resultado.empty:
        raise HTTPException(
            status_code=404,
            detail="No hay vacantes disponibles para este fundo."
        )

    nombres_fundos = {
        1: "Fundo San José",
        2: "Fundo El Oasis",
        3: "Fundo Paracas Norte",
        4: "Fundo Santa Rosa"
    }

    nombre_fundo = nombres_fundos.get(fundo, f"Fundo {fundo}")

    mensaje = f"📋 Vacantes en {nombre_fundo}:\n\n"

    for _, row in resultado.iterrows():
        mensaje += f"🔹 {row['Nombre del Puesto']}\n"
        mensaje += f"   - {row['Detalle Breve']}\n"
        mensaje += f"   - Edad: {row['Edad']}\n"
        mensaje += f"   - Requisito: {row['Requisito Adicional']}\n\n"

    return {"mensaje": mensaje}
