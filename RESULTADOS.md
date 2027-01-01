# Resultados del modelo

_Actualizado automáticamente: 2027-01-01 10:44 UTC_

## Cómo leer esto

- **Aciertos %**: cuántas apuestas se ganaron. *No* es la medida importante: apostar a favoritos da muchos aciertos y aun así pierde dinero.
- **ROI %**: ganancia por cada unidad apostada. Es lo que decide si el modelo sirve.
- **CLV %**: cuánto mejor fue nuestra cuota que la cuota justa de Pinnacle al cierre. Si es positivo de forma sostenida, hay ventaja real aunque el ROI tarde en notarse.
- Todas las apuestas son a 1 unidad fija.

## 1. Picks publicados (en vivo, verificables)
Cada pick se guardó en `picks/historial.csv` **antes** del partido. El historial de commits de GitHub muestra la fecha y hora exactas de publicación.

| grupo | apuestas | aciertos_% | cuota_media | beneficio_u | roi_% | clv_% |
|---|---|---|---|---|---|---|
| Total | 3 | 0.0 | 4.62 | -3.0 | -100.0 | -11.0 |
| B1 | 1 | 0.0 | 4.75 | -1.0 | -100.0 | -24.1 |
| SP2 | 1 | 0.0 | 5.5 | -1.0 | -100.0 | -4.2 |
| SWZ | 1 | 0.0 | 3.6 | -1.0 | -100.0 | -4.6 |

Pendientes de jugarse: **1**


### Últimos 30 picks

| fecha | liga | local | visitante | apuesta | cuota | estado | marcador | beneficio |
|---|---|---|---|---|---|---|---|---|
| 2027-01-04 | SP2 | Eldense | Ceuta | Visitante | 5.5 | pendiente | — | — |
| 2026-12-27 | B1 | Gent | Antwerp | Visitante | 4.75 | calificado | 3-0 | -1.0 |
| 2026-12-20 | SWZ | Thun | Sion | Local | 3.6 | calificado | 0-1 | -1.0 |
| 2026-12-20 | SP2 | Andorra | Cadiz | Visitante | 5.5 | calificado | 1-0 | -1.0 |

## 2. Backtest (simulación con datos pasados)

Periodo: **2022-07-01 a 2026-12-23** · Partidos evaluados: **42,937**

Precisión de probabilidades (Brier, más bajo = mejor): mercado Pinnacle **0.5978** vs. modelo Elo solo **0.6107**.

### Estrategia `mercado`
Usa la cuota de Pinnacle (sin margen) como probabilidad justa y busca casas que paguen más.

| grupo | apuestas | aciertos_% | cuota_media | beneficio_u | roi_% | clv_% |
|---|---|---|---|---|---|---|
| Total | 5,126 | 31.7 | 3.59 | 134.9 | 2.6 | 4.4 |
| Solo ligas con cuota previa (más realista) | 1,807 | 28.3 | 3.8 | -12.7 | -0.7 | 0.5 |
| Temporada 2022-23 | 1,396 | 31.6 | 3.56 | 6.4 | 0.5 | 6.0 |
| Temporada 2023-24 | 1,307 | 31.9 | 3.62 | 47.4 | 3.6 | 6.0 |
| Temporada 2024-25 | 1,497 | 31.7 | 3.55 | 57.7 | 3.9 | 2.6 |
| Temporada 2025-26 | 692 | 31.1 | 3.68 | 14.2 | 2.1 | 2.4 |
| Temporada 2026-27 | 234 | 33.8 | 3.53 | 9.0 | 3.9 | 3.0 |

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
| SP2 | 230 | 23.9 | 3.72 | -37.2 | -16.2 | -2.2 |
| SWE | 183 | 39.9 | 3.53 | 49.0 | 26.8 | 5.9 |
| SWZ | 168 | 35.1 | 3.38 | 17.1 | 10.2 | 7.1 |
| T1 | 177 | 29.4 | 3.55 | -8.3 | -4.7 | 1.5 |
| USA | 568 | 31.7 | 3.6 | 12.0 | 2.1 | 6.4 |

</details>

### Estrategia `modelo`
Mezcla nuestro modelo Elo con la probabilidad del mercado.

| grupo | apuestas | aciertos_% | cuota_media | beneficio_u | roi_% | clv_% |
|---|---|---|---|---|---|---|
| Total | 17,334 | 27.9 | 3.79 | -827.7 | -4.8 | -1.4 |
| Solo ligas con cuota previa (más realista) | 8,751 | 27.3 | 3.79 | -631.2 | -7.2 | -3.0 |
| Temporada 2022-23 | 4,527 | 27.4 | 3.88 | -209.5 | -4.6 | -0.6 |
| Temporada 2023-24 | 4,251 | 27.9 | 3.79 | -175.7 | -4.1 | -0.9 |
| Temporada 2024-25 | 4,243 | 28.2 | 3.69 | -300.0 | -7.1 | -1.4 |
| Temporada 2025-26 | 3,014 | 28.4 | 3.73 | -137.4 | -4.6 | -2.3 |
| Temporada 2026-27 | 1,299 | 27.3 | 3.97 | -5.2 | -0.4 | -3.5 |

<details><summary>Por liga</summary>

| grupo | apuestas | aciertos_% | cuota_media | beneficio_u | roi_% | clv_% |
|---|---|---|---|---|---|---|
| ARG | 1,539 | 29.1 | 3.68 | -44.4 | -2.9 | 0.1 |
| AUT | 477 | 31.9 | 3.67 | 26.6 | 5.6 | 0.3 |
| B1 | 326 | 28.5 | 3.78 | -7.0 | -2.1 | -2.2 |
| BRA | 1,052 | 26.3 | 3.91 | -52.3 | -5.0 | -0.3 |
| D1 | 488 | 24.2 | 4.04 | -67.5 | -13.8 | -1.4 |
| D2 | 376 | 33.0 | 3.43 | 3.3 | 0.9 | -2.9 |
| DNK | 379 | 24.8 | 3.89 | -56.3 | -14.9 | 0.6 |
| E0 | 561 | 28.3 | 4.1 | 58.1 | 10.3 | -1.7 |
| E1 | 842 | 30.2 | 3.72 | 13.4 | 1.6 | -3.1 |
| E2 | 888 | 30.9 | 3.62 | 3.0 | 0.3 | -3.4 |
| F1 | 428 | 24.8 | 3.9 | -64.3 | -15.0 | -1.4 |
| F2 | 589 | 29.0 | 3.59 | -32.4 | -5.5 | -4.1 |
| G1 | 310 | 23.2 | 4.21 | -41.0 | -13.2 | -2.7 |
| I1 | 501 | 28.1 | 3.77 | -46.5 | -9.3 | -1.7 |
| I2 | 690 | 27.7 | 3.51 | -64.6 | -9.4 | -2.9 |
| JPN | 723 | 32.0 | 3.32 | -23.2 | -3.2 | 0.2 |
| MEX | 739 | 31.3 | 3.73 | 11.1 | 1.5 | 0.6 |
| N1 | 399 | 27.3 | 4.22 | 26.4 | 6.6 | -2.5 |
| NOR | 568 | 23.9 | 4.15 | -68.5 | -12.1 | -0.1 |
| P1 | 271 | 31.7 | 3.67 | 0.7 | 0.2 | -4.6 |
| POL | 596 | 30.2 | 3.62 | -6.6 | -1.1 | -0.3 |
| SC0 | 239 | 23.8 | 3.88 | -36.6 | -15.3 | -3.4 |
| SP1 | 520 | 23.3 | 3.84 | -114.7 | -22.1 | -3.5 |
| SP2 | 829 | 23.2 | 3.87 | -143.6 | -17.3 | -4.3 |
| SWE | 552 | 28.6 | 3.88 | -10.7 | -1.9 | -0.0 |
| SWZ | 440 | 31.6 | 3.78 | 51.2 | 11.6 | 0.7 |
| T1 | 494 | 24.1 | 3.62 | -117.8 | -23.9 | -3.5 |
| USA | 1,518 | 26.5 | 4.03 | -23.3 | -1.5 | 0.7 |

</details>

### Referencia: apostar siempre a favoritos muy claros (cuota ≤ 1,40)
Sirve para ver por qué un % alto de aciertos no significa ganar dinero.

| grupo | apuestas | aciertos_% | cuota_media | beneficio_u | roi_% | clv_% |
|---|---|---|---|---|---|---|
| Favoritos | 3,284 | 79.8 | 1.28 | 69.7 | 2.1 | -1.7 |

**Advertencias del backtest:** las cuotas "máximas" vienen de muchas casas; no todas aceptan clientes en tu país y las casas limitan a quien gana seguido. En las ligas extra solo hay cuotas de cierre, así que su resultado es más optimista. Por eso lo que vale de verdad es la sección 1.
