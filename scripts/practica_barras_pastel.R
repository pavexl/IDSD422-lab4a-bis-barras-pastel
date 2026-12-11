# practica_barras_pastel.R — Práctica guiada 4a-bis (R)
# Completa los pasos marcados con TODO. Ejecuta desde la raíz del repositorio:
#   Rscript scripts/practica_barras_pastel.R
#
# Requiere: ggplot2, dplyr, scales.
#
# Reglas del buen gráfico que debes aplicar:
#   - título que diga qué se muestra
#   - ejes con unidades ("Días registrados", "Ventas (USD)")
#   - escala desde cero en las barras
#   - barras ordenadas por magnitud y horizontales para etiquetas largas
#   - pastel solo con 2–4 categorías y mensaje de proporción
#   - gráficos guardados como archivo en figuras/

library(ggplot2)
library(dplyr)
library(scales)

AZUL <- "#205080"; ORO <- "#8a6d1f"
dir.create("figuras", showWarnings = FALSE)


guardar <- function(p, nombre, width = 7, height = 4) {
  ggsave(file.path("figuras", paste0(nombre, ".png")),
         p, width = width, height = height, dpi = 150, bg = "white")
}


# ---------------------------------------------------------------------------
# TODO 1: carga data/ventas_diarias.csv en `ventas`
#         Pista: read.csv("data/ventas_diarias.csv")
# ---------------------------------------------------------------------------

ventas <- read.csv("data/ventas_diarias.csv")
# ---------------------------------------------------------------------------
# TODO 2: tablas de frecuencia (absoluta y relativa) por región y sucursal
#         Pista: count(region) |> mutate(prop = n / sum(n))
#         Verifica que las absolutas suman 280 y las relativas 1.0.
# ---------------------------------------------------------------------------

# Frecuencia por región
frecuencia_region <- ventas |>
  count(region) |>
  mutate(frecuencia_relativa = n / sum(n))

# Frecuencia por sucursal
frecuencia_sucursal <- ventas |>
  count(sucursal) |>
  mutate(frecuencia_relativa = n / sum(n))

print(frecuencia_region)
print(frecuencia_sucursal)

sum(frecuencia_region$n)
sum(frecuencia_region$frecuencia_relativa)

sum(frecuencia_sucursal$n)
sum(frecuencia_sucursal$frecuencia_relativa)

# ---------------------------------------------------------------------------
# TODO 3: barras de días por región
#         - geom_col() con reorder(region, -n)
#         - labs(title, x = "Región", y = "Días registrados")
#         - escala desde cero: scale_y_continuous(limits = c(0, 200))
#         - guardar con guardar(p, "barras_dias_region")
# ---------------------------------------------------------------------------

grafico_dias_region <- ggplot(frecuencia_region,
                              aes(x = reorder(region, -n), y = n)) +
  geom_col(fill = AZUL) +
  labs(
    title = "Días de ventas por región",
    x = "Región",
    y = "Días registrados"
  ) +
  scale_y_continuous(limits = c(0, 200))

guardar(grafico_dias_region, "barras_dias_region")

# ---------------------------------------------------------------------------
# TODO 4: barras de días por sucursal
#         - horizontales: aes(x = n, y = reorder(sucursal, n)) + geom_col()
#         - x = "Días registrados", y = NULL
#         - scale_x_continuous(limits = c(0, 60))
#         - guardar "barras_dias_sucursal"
# ---------------------------------------------------------------------------

grafico_dias_sucursal <- ggplot(frecuencia_sucursal,
                                aes(x = n, y = reorder(sucursal, n))) +
  geom_col(fill = ORO) +
  labs(
    title = "Días de ventas por sucursal",
    x = "Días registrados",
    y = NULL
  ) +
  scale_x_continuous(limits = c(0, 60))

guardar(grafico_dias_sucursal, "barras_dias_sucursal")

# ---------------------------------------------------------------------------
# TODO 5: volumen por región y por sucursal
#         Pista: group_by(region) |> summarise(ventas = sum(ventas))
#                group_by(sucursal) |> summarise(ventas = sum(ventas))
#         Calcula también la venta media por día (volumen / días).
# ---------------------------------------------------------------------------

# Volumen de ventas por región
volumen_region <- ventas |>
  group_by(region) |>
  summarise(
    ventas_totales = sum(ventas),
    dias = n(),
    venta_media_dia = ventas_totales / dias
  )

# Volumen de ventas por sucursal
volumen_sucursal <- ventas |>
  group_by(sucursal) |>
  summarise(
    ventas_totales = sum(ventas),
    dias = n(),
    venta_media_dia = ventas_totales / dias
  )

print(volumen_region)
print(volumen_sucursal)

# ---------------------------------------------------------------------------
# TODO 6: barras de volumen
#         - por región: geom_col(), eje Y "Ventas (USD)",
#           escala desde cero y labels = label_comma().
#         - por sucursal: horizontales y ordenadas por magnitud,
#           eje X "Ventas (USD)".
#         - guardar "barras_volumen_region" y "barras_volumen_sucursal".
# ---------------------------------------------------------------------------
# Volumen de ventas por region
grafico_volumen_region <- ggplot(volumen_region,
                                 aes(x = region, y = ventas_totales)) +
  geom_col(fill = AZUL) +
  labs(
    title = "Volumen de ventas por región",
    x = "Región",
    y = "Ventas (USD)"
  ) +
  scale_y_continuous(
    limits = c(0, 300000),
    labels = label_comma()
  )

guardar(grafico_volumen_region, "barras_volumen_region")

# Volumen de ventas por sucursal
grafico_volumen_sucursal <- ggplot(volumen_sucursal,
                                   aes(x = ventas_totales,
                                       y = reorder(sucursal, ventas_totales))) +
  geom_col(fill = ORO) +
  labs(
    title = "Volumen de ventas por sucursal",
    x = "Ventas (USD)",
    y = NULL
  ) +
  scale_x_continuous(
    limits = c(0, 140000),
    labels = label_comma()
  )

guardar(grafico_volumen_sucursal, "barras_volumen_sucursal")

# ---------------------------------------------------------------------------
# TODO 7: pastel de región (2 categorías)
#         - geom_col(width = 1) + coord_polar("y") + theme_void()
#         - etiquetas con percent(prop, accuracy = 0.1) y geom_text()
#         - guardar "pastel_dias_region"
#         - En el informe: ¿aporta algo frente a las barras?
# ---------------------------------------------------------------------------

grafico_pastel_region <- ggplot(frecuencia_region,
                                aes(x = "", y = n, fill = region)) +
  geom_col(width = 1) +
  coord_polar("y") +
  geom_text(
    aes(label = percent(frecuencia_relativa, accuracy = 0.1)),
    position = position_stack(vjust = 0.5)
  ) +
  labs(
    title = "Proporción de días por región",
    fill = "Región"
  ) +
  theme_void()

guardar(grafico_pastel_region, "pastel_dias_region")

# ---------------------------------------------------------------------------
# TODO 8: pastel de sucursal (5 categorías)
#         - mismo esquema, con la participación por volumen
#         - guardar "pastel_volumen_sucursal"
#         - En el informe: ¿se distingue la porción mayor de la segunda?
# ---------------------------------------------------------------------------

grafico_pastel_sucursal <- ggplot(volumen_sucursal,
                                  aes(x = "", y = ventas_totales, fill = sucursal)) +
  geom_col(width = 1) +
  coord_polar("y") +
  geom_text(
    aes(label = percent(ventas_totales / sum(ventas_totales), accuracy = 0.1)),
    position = position_stack(vjust = 0.5)
  ) +
  labs(
    title = "Participación de ventas por sucursal",
    fill = "Sucursal"
  ) +
  theme_void()

guardar(grafico_pastel_sucursal, "pastel_volumen_sucursal")

# ---------------------------------------------------------------------------
# TODO 9: imprime las tablas de referencia y confirma los 6 gráficos
#         Pista: print(...) y cat("Listo: revisa los gráficos en figuras/\n")
# ---------------------------------------------------------------------------

cat("\n--- TABLAS DE FRECUENCIA ---\n")

print(frecuencia_region)
print(frecuencia_sucursal)

cat("\n--- VOLUMEN DE VENTAS ---\n")

print(volumen_region)
print(volumen_sucursal)

cat("\nListo: revisa los 6 gráficos en figuras/\n")