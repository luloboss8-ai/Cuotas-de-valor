# Cuotas de valor ⚽

Modelo abierto y **verificable** para detectar apuestas de valor en fútbol.

- Descarga resultados y cuotas de 17 ligas europeas y 11 ligas extra (Argentina, Brasil, México, MLS y más).
- Calcula la probabilidad "justa" de cada resultado con el mercado de referencia (Pinnacle) y un modelo Elo propio.
- Publica picks **antes** de cada partido y los guarda en este repositorio. GitHub registra la fecha y hora de cada publicación, así que nadie puede editar los picks después.
- Califica cada pick cuando se juega el partido y mide ROI y CLV.

Todo corre gratis dentro de GitHub. No hace falta instalar nada ni registrarse en ninguna API.

📊 **Resultados:** [RESULTADOS.md](RESULTADOS.md) · 🎯 **Picks pendientes:** [picks/PROXIMOS.md](picks/PROXIMOS.md)

---

## La idea en una frase

No buscamos al equipo que va a ganar. Buscamos **cuotas que pagan más de lo que deberían**.

Si un resultado tiene en realidad un 40 % de probabilidad, su cuota justa es 2,50. Si alguna casa paga 2,80, esa apuesta tiene valor, aunque se pierda 6 de cada 10 veces. A largo plazo, apostar siempre por encima de la cuota justa es lo único que gana dinero. Acertar mucho apostando a favoritos baratos no lo hace (el backtest incluye una comparación que lo demuestra).

## Cómo se mide si funciona

| Métrica | Qué dice | Meta |
|---|---|---|
| **ROI %** | Ganancia por cada unidad apostada | > 0 después de cientos de apuestas |
| **CLV %** | Si nuestra cuota fue mejor que la cuota justa al cierre del mercado | > 0 de forma sostenida |
| Aciertos % | Cuántas apuestas se ganaron | No es una meta en sí misma |

Con menos de unas 300 apuestas los resultados son casi pura suerte. El **CLV** es el indicador que más rápido muestra si hay ventaja real.

---

## Puesta en marcha (sin saber programar)

### 1. Crear la cuenta y el repositorio
1. Entra a [github.com](https://github.com) y crea una cuenta gratis.
2. Arriba a la derecha pulsa **+** → **New repository**.
3. Nombre: `cuotas-valor`. Marca **Public** (para que sea verificable por cualquiera). Pulsa **Create repository**.

### 2. Subir los archivos
1. En la página del repositorio vacío pulsa **uploading an existing file**.
2. Descomprime el `.zip` en tu computador, abre la carpeta `cuotas-valor` y **arrastra todo su contenido** a la ventana del navegador.
3. Abajo pulsa **Commit changes**.

⚠️ **Importante:** la carpeta `.github` empieza con punto y a veces está oculta.
- En **Mac**: dentro de la carpeta, pulsa `Cmd + Shift + .` para ver archivos ocultos.
- En **Windows**: en el Explorador, menú **Vista** → marca **Elementos ocultos**.

Revisa que en GitHub aparezca la carpeta `.github/workflows` con dos archivos. Sin ella, nada se ejecuta solo.

### 3. Activar la automatización
1. Ve a la pestaña **Settings** → **Actions** → **General**. Baja hasta **Workflow permissions**, elige **Read and write permissions** y pulsa **Save**.
2. Ve a la pestaña **Actions**. Si GitHub pregunta, pulsa el botón verde para habilitar los workflows.
3. En la lista de la izquierda elige **Backtest** → **Run workflow** → **Run workflow**. Tarda 1 o 2 minutos.
4. Luego elige **Picks diarios** → **Run workflow**.
5. Abre `RESULTADOS.md` y `picks/PROXIMOS.md`: ya deben tener datos.

A partir de ahí, **Picks diarios** corre solo dos veces al día y **Backtest** cada lunes.

---

## Cómo usar los picks

En `picks/PROXIMOS.md` cada pick trae una columna **cuota_minima_apostar**. Busca el partido en tu casa de apuestas:
- Si te ofrecen **esa cuota o más**: hay valor.
- Si te ofrecen menos: ya no hay valor. **No apuestes.**

La "cuota" del pick es la mejor del mercado internacional y puede ser de una casa que no opera en tu país. Por eso lo que importa es la cuota mínima.

`picks/cuotas_justas_proximos.csv` tiene la cuota justa de **todos** los próximos partidos, para comparar con tu casa aunque no haya pick.

---

## Configuración

Todo se controla en [`configuracion.json`](configuracion.json). Para editarlo en GitHub: abre el archivo → icono de lápiz → cambia el valor → **Commit changes**.

| Campo | Qué hace |
|---|---|
| `estrategia_publicada` | `"mercado"` (Pinnacle como referencia) o `"modelo"` (mezcla con el Elo propio) |
| `ventaja_minima` | Ventaja mínima para publicar un pick. `0.03` = 3 % |
| `cuota_minima` / `cuota_maxima` | Rango de cuotas aceptadas |
| `ligas_principales` / `ligas_extra` | Ligas incluidas. Borra una línea para quitar una liga |
| `estrategias.modelo.peso_modelo` | Cuánto pesa el modelo Elo frente al mercado (0 a 1) |

Después de cambiar algo, ejecuta **Backtest** de nuevo para ver el efecto.

---

## Fuente de datos

[football-data.co.uk](https://www.football-data.co.uk): resultados y cuotas de cierre y previas de Pinnacle, además de la mejor cuota y la media del mercado. Es gratis y no pide registro. Las ligas extra solo traen cuotas de cierre, así que su backtest es más optimista. Los próximos partidos de esas ligas aparecen solo si la fuente los publica.

## Estructura

```
configuracion.json        ← lo que puedes editar
src/datos.py              ← descarga y limpia los datos
src/modelo.py             ← Elo y probabilidades
src/estrategia.py         ← detección de valor y métricas
src/backtest.py           ← simulación con temporadas pasadas
src/picks.py              ← publica y califica picks
src/reporte.py            ← genera RESULTADOS.md y PROXIMOS.md
picks/historial.csv       ← registro verificable de todos los picks
.github/workflows/        ← automatización
```

## Hoja de ruta

- [x] Fase 1: datos gratis, modelo base, backtest honesto, picks verificables
- [ ] Fase 2: alineaciones y lesiones (API-Football, plan gratis de 100 peticiones al día)
- [ ] Fase 3: cuotas en tiempo real de más casas (OddsPapi / The Odds API, planes gratis)
- [ ] Fase 4: xG, descanso entre partidos, clima (Open-Meteo)
- [ ] Fase 5: página web con gráficos

## Advertencias

- Esto es un proyecto de análisis, no una garantía. Lo normal es que el mercado sea muy difícil de batir.
- Las casas suelen limitar las cuentas que ganan de forma constante.
- Recomendado: al menos 3 a 6 meses de picks publicados sin dinero real antes de decidir nada.
- Apuesta solo lo que puedas perder. Si deja de ser un juego, busca ayuda.
