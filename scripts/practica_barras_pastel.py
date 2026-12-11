# practica_barras_pastel.py — Práctica guiada 4a-bis (Python)
# Completa los pasos marcados con TODO. Ejecuta desde la raíz del repositorio:
#   python scripts/practica_barras_pastel.py
#
# Requiere: pandas, matplotlib.
#
# Reglas del buen gráfico que debes aplicar:
#   - título que diga qué se muestra
#   - ejes con unidades ("Días registrados", "Ventas (USD)")
#   - escala desde cero en las barras
#   - barras ordenadas por magnitud y horizontales para etiquetas largas
#   - pastel solo con 2–4 categorías y mensaje de proporción
#   - gráficos guardados como archivo en figuras/

from pathlib import Path

import matplotlib

matplotlib.use("Agg")  # permite ejecutar sin pantalla

import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.ticker import FuncFormatter

AZUL, ORO = "#205080", "#8a6d1f"
SALIDA = Path("figuras")
SALIDA.mkdir(exist_ok=True)


def guardar(fig, nombre):
    """Guarda la figura como PNG y libera la memoria."""
    fig.tight_layout()
    fig.savefig(SALIDA / f"{nombre}.png", dpi=150, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def main():
    # ------------------------------------------------------------------
    # TODO 1: carga data/ventas_diarias.csv en `ventas`
    #         Pista: pd.read_csv("data/ventas_diarias.csv")
    # ------------------------------------------------------------------
    ventas = pd.read_csv("data/ventas_diarias.csv")

    # ------------------------------------------------------------------
    # TODO 2: tablas de frecuencia (absoluta y relativa) por región y sucursal
    #         Pista: value_counts() y value_counts(normalize=True)
    #         Verifica que las absolutas suman 280 y las relativas 1.0.
    # ------------------------------------------------------------------
    #Frecuencias por region
    frecuencia_region = ventas["region"].value_counts()
    relativa_region = ventas["region"].value_counts(normalize=True)

    #Frecuencias por sucursal
    frecuencia_sucursal = ventas["sucursal"].value_counts()
    relativa_sucursal = ventas["sucursal"].value_counts(normalize=True)

    #Construccion de las tablas de frecuencia
    tabla_region = pd.DataFrame({
        "Frecuencia absoluta": frecuencia_region,
        "Frecuencia relativa": relativa_region
    })

    tabla_sucursal = pd.DataFrame({
        "Frecuencia absoluta": frecuencia_sucursal,
        "Frecuencia relativa": relativa_sucursal
    })

    # Verificacion de las frecuencias
    print("\nVerificacion de las frecuencuas:")
    print("Total de registros por region:", frecuencia_region.sum())
    print("Total de registros por sucursal:", frecuencia_sucursal.sum())
    print("Suma de frecuencias relativas por region:", relativa_region.sum())
    print("Suma de frecuencias relativas por sucursal:", relativa_sucursal.sum())

    print("\nTabla de frecuencuas por region:")
    print(tabla_region)

    print("\nTabla de frecuencuas por sucursal:")
    print(tabla_sucursal)

    # ------------------------------------------------------------------
    # TODO 3: barras de días por región
    #         - `plot(kind="bar")`
    #         - título, xlabel "Región", ylabel "Días registrados"
    #         - escala desde cero (set_ylim(0, 200))
    #         - guardar con guardar(fig, "barras_dias_region")
    # ------------------------------------------------------------------
    #Grafico de barras de dias por region
    fig, ax = plt.subplots(figsize=(6, 3.8))

    frecuencia_region.plot(
        kind="bar",
        color=AZUL,
        edgecolor="black",
        ax=ax
    )

    ax.set_title("Dias de ventas por region")
    ax.set_xlabel("Region")
    ax.set_ylabel("Dias registrados")
    ax.set_ylim(0, 200)

    guardar(fig, "barras_dias_region")

    # ------------------------------------------------------------------
    # TODO 4: barras de días por sucursal
    #         - horizontales: `plot(kind="barh")`
    #         - xlabel "Días registrados", xlim 0–60
    #         - guardar con guardar(fig, "barras_dias_sucursal")
    # ------------------------------------------------------------------
    #Grafico de barras de dias por sucursal
    fig, ax = plt.subplots(figsize=(7, 4))

    frecuencia_sucursal.plot(
        kind="barh",
        color=ORO,
        edgecolor="black",
        ax=ax
    )

    ax.set_title("Dias de ventas por sucursal")
    ax.set_xlabel("Dias registrados")
    ax.set_ylabel("Sucursal")
    ax.set_xlim(0, 60)

    guardar(fig, "barras_dias_sucursal")

    # ------------------------------------------------------------------
    # TODO 5: volumen por región y por sucursal
    #         Pista: ventas.groupby("region")["ventas"].sum()
    #                ventas.groupby("sucursal")["ventas"].sum()
    #         Calcula también la venta media por día (volumen / días).
    # ------------------------------------------------------------------
    #Ventas totales por region
    volumen_region = ventas.groupby("region")["ventas"].sum()

    #Ventas totales por sucursal
    volumen_sucursal = ventas.groupby("sucursal")["ventas"].sum()

    #Venta media diaria por region
    media_region = volumen_region / frecuencia_region

    #Venta media diaria por sucursal
    media_sucursal = volumen_sucursal / frecuencia_sucursal

    print("\nVentas totales por región:")
    print(volumen_region)

    print("\nVentas totales por sucursal:")
    print(volumen_sucursal)

    print("\nVenta media diaria por región:")
    print(media_region)

    print("\nVenta media diaria por sucursal:")
    print(media_sucursal)

    print("\nComprobación de totales:")
    print("Total por región:", volumen_region.sum())
    print("Total por sucursal:", volumen_sucursal.sum())

    print("\nComprobación de Guayaquil Norte:")
    print("Venta total:", volumen_sucursal["Guayaquil Norte"])
    print(
        "Promedio x días:",
        media_sucursal["Guayaquil Norte"] *
        frecuencia_sucursal["Guayaquil Norte"]
    )

    # ------------------------------------------------------------------
    # TODO 6: barras de volumen
    #         - por región: barras verticales, eje Y "Ventas (USD)",
    #           escala desde cero y separador de miles.
    #         - por sucursal: barras horizontales y ordenadas por magnitud,
    #           eje X "Ventas (USD)".
    #         - guardar "barras_volumen_region" y "barras_volumen_sucursal".
    # ------------------------------------------------------------------

    # Gráfico de volumen por región
    fig, ax = plt.subplots(figsize=(6, 3.8))

    volumen_region.sort_values().plot(
        kind="bar",
        color=AZUL,
        edgecolor="black",
        ax=ax
    )

    ax.set_title("Volumen de ventas por región")
    ax.set_xlabel("Región")
    ax.set_ylabel("Ventas (USD)")
    ax.set_ylim(bottom=0)

    ax.yaxis.set_major_formatter(
        FuncFormatter(lambda x, pos: f"{x:,.0f}")
    )

    ax.tick_params(axis="x", rotation=0)

    guardar(fig, "barras_volumen_region")



    # Gráfico de volumen por sucursal
    fig, ax = plt.subplots(figsize=(7, 4))

    volumen_sucursal.sort_values().plot(
        kind="barh",
        color=ORO,
        edgecolor="black",
        ax=ax
    )

    ax.set_title("Volumen de ventas por sucursal")
    ax.set_xlabel("Ventas (USD)")
    ax.set_ylabel("Sucursal")
    ax.set_xlim(left=0)

    ax.xaxis.set_major_formatter(
        FuncFormatter(lambda x, pos: f"{x:,.0f}")
    )

    guardar(fig, "barras_volumen_sucursal")

    # ------------------------------------------------------------------
    # TODO 7: pastel de región (2 categorías)
    #         - `plot(kind="pie", autopct="%.1f%%", startangle=90)`
    #         - sin ylabel; título "Proporción de días por región"
    #         - guardar "pastel_dias_region"
    #         - En el informe: ¿aporta algo frente a las barras?
    # ------------------------------------------------------------------

    # Gráfico de pastel por región
    fig, ax = plt.subplots(figsize=(6, 4))

    frecuencia_region.plot(
        kind="pie",
        autopct="%.1f%%",
        startangle=90,
        colors=[AZUL, ORO],
        ax=ax
    )

    ax.set_title("Proporción de días por región")
    ax.set_ylabel("")

    guardar(fig, "pastel_dias_region")

    # ------------------------------------------------------------------
    # TODO 8: pastel de sucursal (5 categorías)
    #         - mismo esquema, con la participación por volumen
    #         - guardar "pastel_volumen_sucursal"
    #         - En el informe: ¿se distingue la porción mayor de la segunda?
    # ------------------------------------------------------------------

    fig, ax = plt.subplots(figsize=(7, 5))

    volumen_sucursal.plot(
        kind="pie",
        autopct="%.1f%%",
        startangle=90,
        ax=ax
    )

    ax.set_title("Participación de ventas por sucursal")
    ax.set_ylabel("")

    guardar(fig, "pastel_volumen_sucursal")

    # ------------------------------------------------------------------
    # TODO 9: imprime las tablas de referencia y confirma los 6 gráficos
    #         Pista: print(pd.DataFrame({...})) y un print final.
    # ------------------------------------------------------------------

    # Tabla de referencia por región
    tabla_region_final = pd.DataFrame({
        "Dias": frecuencia_region,
        "Proporcion (%)": relativa_region * 100,
        "Ventas (USD)": volumen_region,
        "Media diaria (USD)": media_region
    })

    print("\nTabla de referencia por región:")
    print(tabla_region_final.round(2))

    # Tabla de referencia por sucursal
    tabla_sucursal_final = pd.DataFrame({
        "Dias": frecuencia_sucursal,
        "Proporcion (%)": relativa_sucursal * 100,
        "Ventas (USD)": volumen_sucursal,
        "Media diaria (USD)": media_sucursal
    })

    print("\nTabla de referencia por sucursal:")
    print(tabla_sucursal_final.round(2))

    # Confirmación de los seis gráficos
    graficos = [
        "barras_dias_region.png",
        "barras_dias_sucursal.png",
        "barras_volumen_region.png",
        "barras_volumen_sucursal.png",
        "pastel_dias_region.png",
        "pastel_volumen_sucursal.png"
    ]

    print("\nVerificación de gráficos:")
    for grafico in graficos:
        print(grafico, ":", (SALIDA / grafico).exists())

    print(f"Listo: revisa los gráficos en {SALIDA}/")


if __name__ == "__main__":
    main()
