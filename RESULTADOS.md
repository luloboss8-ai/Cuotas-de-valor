# Resultados del modelo

_Actualizado automáticamente: 2026-12-18 23:31 UTC_

## Cómo leer esto

- **Aciertos %**: cuántas apuestas se ganaron. *No* es la medida importante: apostar a favoritos da muchos aciertos y aun así pierde dinero.
- **ROI %**: ganancia por cada unidad apostada. Es lo que decide si el modelo sirve.
- **CLV %**: cuánto mejor fue nuestra cuota que la cuota justa de Pinnacle al cierre. Si es positivo de forma sostenida, hay ventaja real aunque el ROI tarde en notarse.
- Todas las apuestas son a 1 unidad fija.

## 1. Picks publicados (en vivo, verificables)
Cada pick se guardó en `picks/historial.csv` **antes** del partido. El historial de commits de GitHub muestra la fecha y hora exactas de publicación.

_Aún no hay picks publicados._

## 2. Backtest (simulación con datos pasados)

Periodo: **2022-07-01 a 2026-01-15** · Partidos evaluados: **32,981**

Precisión de probabilidades (Brier, más bajo = mejor): mercado Pinnacle **0.5969** vs. modelo Elo solo **0.6106**.

### Estrategia `mercado`
Usa la cuota de Pinnacle (sin margen) como probabilidad justa y busca casas que paguen más.

| grupo | apuestas | aciertos_% | cuota_media | beneficio_u | roi_% | clv_% |
|---|---|---|---|---|---|---|
| Total | 5,797 | 30.4 | 3.71 | 123.6 | 2.1 | 5.4 |
| Solo ligas con cuota previa (más realista) | 2,397 | 27.2 | 3.94 | -13.0 | -0.5 | 3.5 |
| Temporada 2022-23 | 1,967 | 30.9 | 3.63 | 24.2 | 1.2 | 5.4 |
| Temporada 2023-24 | 1,729 | 30.9 | 3.68 | 54.6 | 3.2 | 5.4 |
| Temporada 2024-25 | 1,495 | 29.7 | 3.8 | 58.8 | 3.9 | 4.7 |
| Temporada 2025-26 | 606 | 28.9 | 3.84 | -14.0 | -2.3 | 7.1 |

<details><summary>Por liga</summary>

| grupo | apuestas | aciertos_% | cuota_media | beneficio_u | roi_% | clv_% |
|---|---|---|---|---|---|---|
| ARG | 669 | 36.6 | 3.3 | 76.4 | 11.4 | 6.8 |
| AUT | 188 | 33.5 | 3.66 | 29.4 | 15.6 | 7.7 |
| B1 | 105 | 23.8 | 4.1 | -17.0 | -16.2 | 3.7 |
| BRA | 391 | 34.0 | 3.59 | 30.0 | 7.7 | 6.4 |
| D1 | 131 | 28.2 | 4.21 | 13.7 | 10.5 | 5.3 |
| D2 | 105 | 20.0 | 3.87 | -29.2 | -27.8 | 2.2 |
| DNK | 188 | 33.5 | 3.83 | 29.4 | 15.7 | 5.9 |
| E0 | 180 | 23.3 | 4.38 | -12.4 | -6.9 | 2.8 |
| E1 | 132 | 29.5 | 4.05 | 8.9 | 6.8 | 3.5 |
| E2 | 191 | 25.7 | 4.06 | -7.8 | -4.1 | 2.5 |
| F1 | 161 | 24.8 | 3.94 | -9.9 | -6.2 | 4.0 |
| F2 | 148 | 31.1 | 3.53 | 8.8 | 5.9 | 2.8 |
| G1 | 105 | 28.6 | 4.08 | 9.4 | 9.0 | 3.1 |
| I1 | 194 | 32.5 | 3.94 | 38.5 | 19.8 | 5.6 |
| I2 | 198 | 35.9 | 3.52 | 42.4 | 21.4 | 4.4 |
| JPN | 323 | 30.0 | 3.42 | -25.2 | -7.8 | 7.1 |
| MEX | 284 | 29.9 | 3.61 | -6.2 | -2.2 | 7.0 |
| N1 | 93 | 20.4 | 4.59 | -11.7 | -12.6 | 3.3 |
| NOR | 182 | 25.8 | 3.82 | -32.1 | -17.6 | 6.7 |
| P1 | 53 | 26.4 | 3.82 | -7.2 | -13.6 | 1.9 |
| POL | 230 | 31.3 | 3.5 | -1.7 | -0.7 | 6.5 |
| SC0 | 53 | 20.8 | 4.34 | -11.6 | -21.8 | 2.1 |
| SP1 | 167 | 28.1 | 3.92 | 8.4 | 5.1 | 3.7 |
| SP2 | 190 | 24.7 | 3.54 | -30.1 | -15.8 | 2.8 |
| SWE | 209 | 37.8 | 3.63 | 45.0 | 21.6 | 6.2 |
| SWZ | 166 | 30.1 | 3.49 | -5.4 | -3.3 | 7.3 |
| T1 | 191 | 27.2 | 3.84 | -6.3 | -3.3 | 3.1 |
| USA | 570 | 30.5 | 3.64 | -3.0 | -0.5 | 6.5 |

</details>

### Estrategia `modelo`
Mezcla nuestro modelo Elo con la probabilidad del mercado.

| grupo | apuestas | aciertos_% | cuota_media | beneficio_u | roi_% | clv_% |
|---|---|---|---|---|---|---|
| Total | 16,383 | 28.1 | 3.8 | -612.0 | -3.7 | -0.2 |
| Solo ligas con cuota previa (más realista) | 9,102 | 27.8 | 3.81 | -504.2 | -5.5 | -1.2 |
| Temporada 2022-23 | 5,352 | 28.2 | 3.84 | -166.7 | -3.1 | 0.0 |
| Temporada 2023-24 | 5,051 | 28.2 | 3.77 | -203.5 | -4.0 | -0.3 |
| Temporada 2024-25 | 4,486 | 27.8 | 3.79 | -228.5 | -5.1 | -0.7 |
| Temporada 2025-26 | 1,494 | 28.4 | 3.82 | -13.3 | -0.9 | 0.6 |

<details><summary>Por liga</summary>

| grupo | apuestas | aciertos_% | cuota_media | beneficio_u | roi_% | clv_% |
|---|---|---|---|---|---|---|
| ARG | 1,304 | 28.8 | 3.7 | -29.1 | -2.2 | 0.7 |
| AUT | 382 | 31.4 | 3.7 | 25.8 | 6.8 | 1.7 |
| B1 | 322 | 25.5 | 3.85 | -30.0 | -9.3 | -0.4 |
| BRA | 901 | 26.0 | 3.95 | -38.8 | -4.3 | 0.9 |
| D1 | 580 | 27.6 | 3.99 | 7.2 | 1.2 | 0.4 |
| D2 | 428 | 32.0 | 3.53 | 7.6 | 1.8 | -0.9 |
| DNK | 322 | 24.2 | 3.86 | -54.5 | -16.9 | 1.6 |
| E0 | 703 | 26.9 | 4.09 | 10.4 | 1.5 | 0.5 |
| E1 | 863 | 30.7 | 3.72 | 32.5 | 3.8 | -1.8 |
| E2 | 836 | 31.7 | 3.63 | 22.2 | 2.7 | -1.9 |
| F1 | 535 | 26.7 | 3.88 | -47.8 | -8.9 | 0.6 |
| F2 | 543 | 32.0 | 3.57 | 12.0 | 2.2 | -2.5 |
| G1 | 263 | 22.4 | 4.35 | -28.8 | -11.0 | -0.9 |
| I1 | 602 | 27.9 | 3.75 | -64.3 | -10.7 | -0.3 |
| I2 | 578 | 27.0 | 3.47 | -79.9 | -13.8 | -2.4 |
| JPN | 667 | 32.4 | 3.3 | -11.1 | -1.7 | 0.7 |
| MEX | 611 | 30.1 | 3.78 | 7.0 | 1.1 | 1.2 |
| N1 | 396 | 28.8 | 4.25 | 48.6 | 12.3 | -1.0 |
| NOR | 475 | 24.0 | 4.17 | -54.5 | -11.5 | 0.9 |
| P1 | 272 | 26.5 | 3.86 | -43.6 | -16.0 | -2.4 |
| POL | 512 | 29.3 | 3.63 | -25.0 | -4.9 | 0.8 |
| SC0 | 214 | 21.0 | 3.94 | -46.4 | -21.7 | -2.2 |
| SP1 | 633 | 25.9 | 3.87 | -88.5 | -14.0 | -1.8 |
| SP2 | 783 | 24.9 | 3.78 | -121.9 | -15.6 | -2.3 |
| SWE | 473 | 30.2 | 3.88 | 14.8 | 3.1 | 1.0 |
| SWZ | 375 | 31.5 | 3.71 | 34.3 | 9.2 | 1.4 |
| T1 | 551 | 25.6 | 3.71 | -93.5 | -17.0 | -1.8 |
| USA | 1,259 | 27.4 | 4.0 | 23.4 | 1.9 | 1.2 |

</details>

### Referencia: apostar siempre a favoritos muy claros (cuota ≤ 1,40)
Sirve para ver por qué un % alto de aciertos no significa ganar dinero.

| grupo | apuestas | aciertos_% | cuota_media | beneficio_u | roi_% | clv_% |
|---|---|---|---|---|---|---|
| Favoritos | 2,397 | 80.3 | 1.28 | 65.9 | 2.8 | -2.0 |

**Advertencias del backtest:** las cuotas "máximas" vienen de muchas casas; no todas aceptan clientes en tu país y las casas limitan a quien gana seguido. En las ligas extra solo hay cuotas de cierre, así que su resultado es más optimista. Por eso lo que vale de verdad es la sección 1.
