# Resultados del modelo

_Actualizado automáticamente: 2026-12-24 17:40 UTC_

## Cómo leer esto

- **Aciertos %**: cuántas apuestas se ganaron. *No* es la medida importante: apostar a favoritos da muchos aciertos y aun así pierde dinero.
- **ROI %**: ganancia por cada unidad apostada. Es lo que decide si el modelo sirve.
- **CLV %**: cuánto mejor fue nuestra cuota que la cuota justa de Pinnacle al cierre. Si es positivo de forma sostenida, hay ventaja real aunque el ROI tarde en notarse.
- Todas las apuestas son a 1 unidad fija.

## 1. Picks publicados (en vivo, verificables)
Cada pick se guardó en `picks/historial.csv` **antes** del partido. El historial de commits de GitHub muestra la fecha y hora exactas de publicación.

| grupo | apuestas | aciertos_% | cuota_media | beneficio_u | roi_% | clv_% |
|---|---|---|---|---|---|---|
| Total | 2 | 0.0 | 4.55 | -2.0 | -100.0 | -4.4 |
| SP2 | 1 | 0.0 | 5.5 | -1.0 | -100.0 | -4.2 |
| SWZ | 1 | 0.0 | 3.6 | -1.0 | -100.0 | -4.6 |

Pendientes de jugarse: **1**


### Últimos 30 picks

| fecha | liga | local | visitante | apuesta | cuota | estado | marcador | beneficio |
|---|---|---|---|---|---|---|---|---|
| 2026-12-27 | B1 | Gent | Antwerp | Visitante | 4.75 | pendiente | — | — |
| 2026-12-20 | SWZ | Thun | Sion | Local | 3.6 | calificado | 0-1 | -1.0 |
| 2026-12-20 | SP2 | Andorra | Cadiz | Visitante | 5.5 | calificado | 1-0 | -1.0 |

## 2. Backtest (simulación con datos pasados)

Periodo: **2022-07-01 a 2026-12-17** · Partidos evaluados: **42,777**

Precisión de probabilidades (Brier, más bajo = mejor): mercado Pinnacle **0.5979** vs. modelo Elo solo **0.6108**.

### Estrategia `mercado`
Usa la cuota de Pinnacle (sin margen) como probabilidad justa y busca casas que paguen más.

| grupo | apuestas | aciertos_% | cuota_media | beneficio_u | roi_% | clv_% |
|---|---|---|---|---|---|---|
| Total | 5,125 | 31.7 | 3.59 | 135.9 | 2.7 | 4.4 |
| Solo ligas con cuota previa (más realista) | 1,806 | 28.3 | 3.8 | -11.7 | -0.6 | 0.5 |
| Temporada 2022-23 | 1,396 | 31.6 | 3.56 | 6.4 | 0.5 | 6.0 |
| Temporada 2023-24 | 1,307 | 31.9 | 3.62 | 47.4 | 3.6 | 6.0 |
| Temporada 2024-25 | 1,497 | 31.7 | 3.55 | 57.8 | 3.9 | 2.6 |
| Temporada 2025-26 | 692 | 31.1 | 3.68 | 14.2 | 2.1 | 2.4 |
| Temporada 2026-27 | 233 | 33.9 | 3.53 | 10.0 | 4.3 | 3.0 |

<details><summary>Por liga</summary>

| grupo | apuestas | aciertos_% | cuota_media | beneficio_u | roi_% | clv_% |
|---|---|---|---|---|---|---|
| ARG | 695 | 38.1 | 3.23 | 95.4 | 13.7 | 6.6 |
| AUT | 185 | 30.3 | 3.61 | 0.5 | 0.3 | 6.8 |
| B1 | 168 | 29.2 | 3.75 | 1.0 | 0.6 | -1.2 |
| BRA | 364 | 34.9 | 3.43 | 22.3 | 6.1 | 6.2 |
| D1 | 51 | 25.5 | 4.22 | 3.3 | 6.5 | 4.0 |
| D2 | 57 | 29.8 | 3.76 | -2.5 | -4.4 | -2.0 |
| DNK | 171 | 29.8 | 3.73 | -2.4 | -1.4 | 5.9 |
| E0 | 30 | 23.3 | 4.36 | -0.2 | -0.6 | 1.8 |
| E1 | 41 | 31.7 | 3.95 | 7.7 | 18.9 | 1.5 |
| E2 | 93 | 24.7 | 4.06 | -8.9 | -9.6 | 2.1 |
| F1 | 68 | 23.5 | 3.92 | -12.0 | -17.7 | 6.1 |
| F2 | 124 | 24.2 | 3.69 | -23.3 | -18.8 | -2.4 |
| G1 | 184 | 26.6 | 3.93 | -3.7 | -2.0 | -1.1 |
| I1 | 93 | 33.3 | 4.04 | 24.0 | 25.8 | 5.5 |
| I2 | 201 | 31.3 | 3.6 | 10.2 | 5.0 | 2.5 |
| JPN | 311 | 30.5 | 3.4 | -22.0 | -7.1 | 6.9 |
| MEX | 291 | 33.3 | 3.54 | 15.2 | 5.2 | 7.1 |
| N1 | 71 | 19.7 | 4.29 | -15.0 | -21.1 | -0.6 |
| NOR | 173 | 26.6 | 3.77 | -29.5 | -17.1 | 6.4 |
| P1 | 85 | 38.8 | 3.39 | 21.1 | 24.8 | -1.8 |
| POL | 210 | 31.4 | 3.4 | -9.9 | -4.7 | 6.3 |
| SC0 | 56 | 32.1 | 4.18 | 10.7 | 19.2 | -1.4 |
| SP1 | 78 | 37.2 | 3.66 | 20.4 | 26.2 | 3.2 |
| SP2 | 229 | 24.0 | 3.72 | -36.2 | -15.8 | -2.2 |
| SWE | 183 | 39.9 | 3.53 | 49.0 | 26.8 | 5.9 |
| SWZ | 168 | 35.1 | 3.38 | 17.1 | 10.2 | 7.1 |
| T1 | 177 | 29.4 | 3.55 | -8.3 | -4.7 | 1.5 |
| USA | 568 | 31.7 | 3.6 | 12.0 | 2.1 | 6.4 |

</details>

### Estrategia `modelo`
Mezcla nuestro modelo Elo con la probabilidad del mercado.

| grupo | apuestas | aciertos_% | cuota_media | beneficio_u | roi_% | clv_% |
|---|---|---|---|---|---|---|
| Total | 17,318 | 27.9 | 3.79 | -817.1 | -4.7 | -1.4 |
| Solo ligas con cuota previa (más realista) | 8,740 | 27.3 | 3.79 | -618.6 | -7.1 | -2.9 |
| Temporada 2022-23 | 4,531 | 27.4 | 3.88 | -207.1 | -4.6 | -0.6 |
| Temporada 2023-24 | 4,251 | 27.9 | 3.79 | -181.2 | -4.3 | -0.9 |
| Temporada 2024-25 | 4,249 | 28.2 | 3.69 | -292.2 | -6.9 | -1.4 |
| Temporada 2025-26 | 3,012 | 28.4 | 3.73 | -136.0 | -4.5 | -2.3 |
| Temporada 2026-27 | 1,275 | 27.4 | 3.98 | -0.6 | -0.0 | -3.4 |

<details><summary>Por liga</summary>

| grupo | apuestas | aciertos_% | cuota_media | beneficio_u | roi_% | clv_% |
|---|---|---|---|---|---|---|
| ARG | 1,539 | 29.1 | 3.68 | -44.4 | -2.9 | 0.1 |
| AUT | 475 | 32.0 | 3.68 | 30.7 | 6.5 | 0.3 |
| B1 | 326 | 28.5 | 3.78 | -7.0 | -2.1 | -2.2 |
| BRA | 1,051 | 26.5 | 3.9 | -49.4 | -4.7 | -0.3 |
| D1 | 485 | 24.3 | 4.04 | -64.5 | -13.3 | -1.4 |
| D2 | 374 | 32.9 | 3.43 | 3.2 | 0.9 | -2.9 |
| DNK | 380 | 24.7 | 3.9 | -57.3 | -15.1 | 0.6 |
| E0 | 564 | 28.5 | 4.1 | 62.0 | 11.0 | -1.6 |
| E1 | 841 | 30.2 | 3.72 | 13.4 | 1.6 | -3.1 |
| E2 | 887 | 30.9 | 3.61 | 4.6 | 0.5 | -3.4 |
| F1 | 429 | 24.9 | 3.89 | -63.1 | -14.7 | -1.4 |
| F2 | 591 | 28.9 | 3.59 | -33.6 | -5.7 | -4.1 |
| G1 | 310 | 23.2 | 4.21 | -41.0 | -13.2 | -2.7 |
| I1 | 499 | 27.9 | 3.77 | -51.8 | -10.4 | -1.6 |
| I2 | 687 | 27.7 | 3.51 | -63.6 | -9.3 | -2.9 |
| JPN | 722 | 31.9 | 3.31 | -28.1 | -3.9 | 0.2 |
| MEX | 741 | 31.2 | 3.73 | 9.1 | 1.2 | 0.6 |
| N1 | 396 | 27.5 | 4.23 | 29.4 | 7.4 | -2.5 |
| NOR | 568 | 23.9 | 4.15 | -68.5 | -12.1 | -0.1 |
| P1 | 270 | 31.9 | 3.67 | 1.7 | 0.6 | -4.6 |
| POL | 595 | 30.1 | 3.62 | -7.8 | -1.3 | -0.3 |
| SC0 | 239 | 23.8 | 3.88 | -36.6 | -15.3 | -3.3 |
| SP1 | 521 | 23.2 | 3.85 | -115.7 | -22.2 | -3.5 |
| SP2 | 827 | 23.3 | 3.87 | -138.1 | -16.7 | -4.3 |
| SWE | 552 | 28.6 | 3.88 | -10.7 | -1.9 | -0.0 |
| SWZ | 438 | 31.5 | 3.78 | 50.2 | 11.5 | 0.7 |
| T1 | 494 | 24.1 | 3.62 | -117.8 | -23.9 | -3.5 |
| USA | 1,517 | 26.5 | 4.03 | -22.3 | -1.5 | 0.7 |

</details>

### Referencia: apostar siempre a favoritos muy claros (cuota ≤ 1,40)
Sirve para ver por qué un % alto de aciertos no significa ganar dinero.

| grupo | apuestas | aciertos_% | cuota_media | beneficio_u | roi_% | clv_% |
|---|---|---|---|---|---|---|
| Favoritos | 3,267 | 79.7 | 1.28 | 67.8 | 2.1 | -1.7 |

**Advertencias del backtest:** las cuotas "máximas" vienen de muchas casas; no todas aceptan clientes en tu país y las casas limitan a quien gana seguido. En las ligas extra solo hay cuotas de cierre, así que su resultado es más optimista. Por eso lo que vale de verdad es la sección 1.
