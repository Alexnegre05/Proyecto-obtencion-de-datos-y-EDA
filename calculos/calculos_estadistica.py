import numpy as np
import pandas as pd


def calcular_estadisticas_numericas(df):
    # 1. Seleccionar solo columnas numéricas (excluyendo booleanas)
    df_num = df.select_dtypes(include="number")

    resultados = []

    for col in df_num.columns:

        serie = df_num[col].dropna().astype(float) # lo pasa a float incluido los datos que son decimales

        mitjana = serie.mean() # calcula la mitjana y la mediana

        mediana = serie.median()

        # Puede haber varias modas; cogemos la primera o las unimos si hay empate
        modas = serie.mode()

        moda = ", ".join(modas.astype(str)) if len(modas) <= 3 else f"{modas.iloc[0]} (y {len(modas)} modas en total)"
        # si hay solo de 1 a 3 modas que son iguales las muestra en una lista con un join en formato str, si es mas de 3
        # se coge solo el primer valor y se pone y el numero en total para clarificar

        varianza = serie.var(ddof=0)            # Varianza muestral (/n, para eso el ddof=0)
       

        # Desviación media respecto a la media en valor absoluto
        desv_abs = np.mean(np.abs(serie - mitjana))

        # Desviación cuadrática media
        desv_cuadratica = np.sqrt(np.mean((serie - mitjana) ** 2))

        resultados.append({
            "Variable": col,
            "Mitjana": round(mitjana, 2),
            "Mediana": round(mediana, 2),
            "Moda": moda,
            "Varianza": round(varianza, 2),
            "Desv. valor absoluto": round(desv_abs, 2),
            "Desv. cuadrática": round(desv_cuadratica, 2),
        })

    tabla_estadisticas = pd.DataFrame(resultados)
    return tabla_estadisticas
