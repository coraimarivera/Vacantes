import pandas as pd

def consultar_vacantes(numero_fundo):
    # Leer el Excel
    df = pd.read_excel("vacantes_fundos.xlsx")

    # Filtrar por número de fundo
    resultado = df[df["Numero Fundo"] == numero_fundo]

    if resultado.empty:
        return "No se encontraron vacantes para este fundo."

    mensaje = f"📋 Vacantes disponibles para el fundo {numero_fundo}:\n\n"

    for i, row in resultado.iterrows():
        mensaje += f"🔹 Puesto: {row['Nombre del Puesto']}\n"
        mensaje += f"   - Detalle: {row['Detalle Breve']}\n"
        mensaje += f"   - Edad: {row['Edad']}\n"
        mensaje += f"   - Requisito: {row['Requisito Adicional']}\n\n"

    return mensaje
