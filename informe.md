# Informe — Barras y pastel: reporte para gerencia (Práctica 4a-bis)

**Para:** Gerencia de RetailAndina S.A. · **De:** Equipo de Business Intelligence · **Fecha:** 10/12/2026

## Resumen ejecutivo

El presente informe analiza 280 registros de ventas diarias de RetailAndina S.A., comparando la frecuencia de días registrados y el volumen de ventas en dólares por región y sucursal. Los resultados muestran que la región Sierra concentra el mayor número de días registrados (60%), mientras que Costa presenta una mayor venta media diaria, con USD 2.212,36 frente a USD 1.588,05 de Sierra. Esta diferencia demuestra que tener más días registrados no necesariamente significa generar mayores ventas por día. El análisis permite identificar el rendimiento comercial de cada región y sucursal para apoyar la toma de decisiones de gerencia.

## 1. Tablas de frecuencia

### Por región

| Región | Frecuencia absoluta | Frecuencia relativa |
|---|---:|---:|
| Sierra | 168 | 0.60 |
| Costa | 112 | 0.40 |
| **Total** | **280** | **1.00** |

### Por sucursal

| Sucursal | Frecuencia absoluta | Frecuencia relativa |
|---|---:|---:|
| Quito Norte | 56 | 0.20 |
| Quito Sur | 56 | 0.20 |
| Guayaquil Centro | 56 | 0.20 |
| Guayaquil Norte | 56 | 0.20 |
| Cuenca | 56 | 0.20 |
| **Total** | **280** | **1.00** |

Las frecuencias absolutas representan el número de días registrados para cada región y sucursal, mientras que las frecuencias relativas indican su participación respecto al total de 280 registros. La región Sierra concentra 168 días (60%), frente a los 112 días (40%) de Costa. Las cinco sucursales presentan una distribución uniforme de 56 registros cada una (20%). Estas frecuencias miden la cantidad de días registrados, pero no representan el volumen de ventas generado.

## 2. Barras de días

### Días de venta por región

![Gráfico de barras de días por región](figuras/barras_dias_region.png)

La región Sierra presenta 168 días de venta registrados, equivalentes al 60% del total, mientras que Costa registra 112 días (40%). El gráfico utiliza barras verticales con una escala que inicia en cero, título descriptivo y ejes identificados con sus respectivas unidades. Se observa que Sierra concentra una mayor frecuencia de días registrados.

### Días de venta por sucursal

![Gráfico de barras de días por sucursal](figuras/barras_dias_sucursal.png)

Las cinco sucursales presentan exactamente 56 días registrados cada una, equivalentes al 20% del total. Se utiliza un gráfico de barras horizontales para facilitar la lectura de los nombres de las sucursales y permitir comparar sus frecuencias. Todas las barras tienen la misma longitud, por lo que ninguna sucursal presenta una mayor frecuencia de registros que las demás.

## 3. Días vs. volumen

| Región | Días | % días | Ventas (USD) | % volumen | Venta media por día |
|---|---:|---:|---:|---:|---:|
| Sierra | 168 | 60.00% | 266792 | 51.85% | 1588.05 |
| Costa | 112 | 40.00% | 247784 | 48.15% | 2212.36 |
| **Total** | **280** | **100.00%** | **514576** | **100.00%** | **1837.77** |

La región Sierra concentra la mayor cantidad de días registrados, con 168 días (60%), frente a los 112 días (40%) de Costa. Sin embargo, Costa presenta una mayor venta media diaria, alcanzando USD 2.212,36, mientras que Sierra registra USD 1.588,05. Esta diferencia se debe a que la frecuencia de días mide la cantidad de registros, mientras que el volumen representa el dinero vendido. Por tanto, Sierra acumula mayores ventas totales, pero Costa demuestra un mayor rendimiento promedio por día.

## 4. Barras de volumen

### Volumen de ventas por región

![Gráfico de volumen de ventas por región](figuras/barras_volumen_region.png)

La región Sierra registra ventas por USD 266.792, superando a Costa, que alcanza USD 247.784. Aunque Sierra tiene mayores ventas totales, la diferencia es relativamente pequeña. El gráfico utiliza barras verticales, escala desde cero y valores expresados en dólares, lo que permite comparar directamente el volumen de ventas de ambas regiones.

### Volumen de ventas por sucursal

![Gráfico de volumen de ventas por sucursal](figuras/barras_volumen_sucursal.png)

Guayaquil Centro lidera las ventas con USD 130.917, seguida de Guayaquil Norte con USD 116.867 y Quito Norte con USD 108.537. Quito Sur registra USD 85.784 y Cuenca USD 72.471. Las sucursales están ordenadas de mayor a menor volumen para facilitar su comparación. Se utilizan barras horizontales porque permiten leer claramente los nombres de las sucursales y comparar sus ventas en dólares.

## 5. Pasteles

### Pastel por región: proporción de días

![Gráfico de pastel de proporción de días por región](figuras/pastel_dias_region.png)

El gráfico muestra que Sierra concentra el 60% de los días registrados, mientras que Costa representa el 40%. Permite identificar rápidamente la participación de cada región respecto al total de 280 días. Sin embargo, para comparar con mayor precisión las cantidades entre ambas regiones, el gráfico de barras resulta más adecuado.

### Pastel por sucursal: participación del volumen de ventas

![Gráfico de pastel de participación de ventas por sucursal](figuras/pastel_volumen_sucursal.png)

Guayaquil Centro presenta la mayor participación en las ventas, con el 25.4%, seguida de Guayaquil Norte con el 22.7%, Quito Norte con el 21.1%, Quito Sur con el 16.7% y Cuenca con el 14.1%. Aunque el gráfico permite observar la participación de cada sucursal sobre el volumen total, las diferencias entre algunas porciones son poco evidentes. Por ello, un gráfico de barras horizontales ordenado de mayor a menor sería más adecuado para comparar sus ventas.

## 6. Interpretación para gerencia

Los resultados muestran que la región Costa tiene un mayor rendimiento promedio diario, con USD 2.212,36, frente a USD 1.588,05 de Sierra. Sin embargo, Sierra acumula más ventas totales (USD 266.792) porque registra 168 días de venta, mientras que Costa registra 112 días. Esta diferencia demuestra que tener más días registrados no significa necesariamente vender más por día. Se recomienda a gerencia analizar las estrategias comerciales de Costa para identificar oportunidades de mejora y aplicarlas en Sierra.

## Checklist antes de entregar

- [ ] Las tablas cierran en 280 y 1.0.
- [ ] Los títulos dicen qué se muestra.
- [ ] Los ejes tienen unidades.
- [ ] Las barras arrancan en cero.
- [ ] Las barras de sucursal están ordenadas y son horizontales.
- [ ] El pastel de región tiene una frase de evaluación.
- [ ] El pastel de sucursal tiene un diagnóstico.
- [ ] Cada gráfico tiene 2–3 líneas de interpretación con cifras.
- [ ] El código corre desde la raíz del repositorio.
- [ ] Los gráficos están guardados en `figuras/`.
