import os

import matplotlib.pyplot as plt
import pandas as pd


# Fichero con el dataframe final
FICHERO_FUSIONADO = "data/processed/canciones_fusionado.csv"

# Carpeta donde se guardan las imágenes
CARPETA_IMAGENES = "graficos/imagenes"

# Colores
COLOR_CAJAS = "#b6d5f8"
COLOR_BORDE = "#257de0"
COLOR_MEDIANA = "#0e3d7e"
COLOR_TEXTO = "#191919"
COLOR_TEXTO_SUAVE = "#666666"
COLOR_REJILLA = "#e5e5e5"


def genero_duracion(df=None, minimo_canciones=10):

    # si no nos pasan el dataframe, lo cargamos del csv
    if df is None:
        df = pd.read_csv(FICHERO_FUSIONADO)

    # quitamos las filas con datos imputados y los géneros desconocidos
    df = df[(df["datos_imputados"] == False) & (df["genero"] != "desconocido")]

    # solo los géneros con suficientes canciones (con 1 o 2 canciones la caja no dice nada)
    conteo = df["genero"].value_counts()
    generos = conteo[conteo >= minimo_canciones].index
    df = df[df["genero"].isin(generos)]

    # ordenamos los géneros por su mediana de duración (el más largo arriba)
    orden = df.groupby("genero")["duracion_s"].median().sort_values().index

    # una lista de duraciones por cada género
    duraciones = [df.loc[df["genero"] == genero, "duracion_s"] for genero in orden]
    nombres = [f"{genero} ({conteo[genero]})" for genero in orden]

    figura, ejes = plt.subplots(figsize=(9, 6))

    ejes.boxplot(duraciones, orientation="horizontal", tick_labels=nombres, widths=0.6, patch_artist=True,
                 boxprops=dict(facecolor=COLOR_CAJAS, color=COLOR_BORDE),
                 whiskerprops=dict(color=COLOR_BORDE),
                 capprops=dict(color=COLOR_BORDE),
                 medianprops=dict(color=COLOR_MEDIANA, linewidth=2),
                 flierprops=dict(marker="o", markersize=4, markerfacecolor=COLOR_BORDE,
                                 markeredgecolor="none", alpha=0.5))

    # línea con la mediana de todas las canciones, para comparar
    mediana_total = df["duracion_s"].median()
    ejes.axvline(mediana_total, color=COLOR_TEXTO_SUAVE, linestyle="--", linewidth=1)
    ejes.text(mediana_total, len(orden) + 0.6, f" mediana total: {mediana_total:.0f} s",
              color=COLOR_TEXTO_SUAVE, fontsize=9)

    ejes.set_title("Duración de las canciones por género", loc="left", color=COLOR_TEXTO, fontsize=13, pad=18)
    ejes.set_xlabel("duración (segundos)", color=COLOR_TEXTO_SUAVE)
    ejes.set_ylabel(f"género (número de canciones, mínimo {minimo_canciones})", color=COLOR_TEXTO_SUAVE)

    # rejilla suave y sin bordes que no hacen falta
    ejes.grid(axis="x", color=COLOR_REJILLA, linewidth=0.8)
    ejes.set_axisbelow(True)
    for borde in ["top", "right"]:
        ejes.spines[borde].set_visible(False)
    ejes.tick_params(colors=COLOR_TEXTO_SUAVE, length=0)

    plt.tight_layout()

    # guardamos la imagen y la mostramos
    os.makedirs(CARPETA_IMAGENES, exist_ok=True)
    plt.savefig(f"{CARPETA_IMAGENES}/cajas_genero_duracion.png", dpi=150)
    plt.show()

    # tabla con los datos del gráfico
    resumen = df.groupby("genero")["duracion_s"].describe()[["count", "min", "25%", "50%", "75%", "max"]]
    return resumen.loc[orden[::-1]]


if __name__ == "__main__":
    print(genero_duracion())