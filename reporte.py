"""Genera RESULTADOS.md y picks/PROXIMOS.md (GitHub los muestra como páginas legibles)."""
from __future__ import annotations

import json
from datetime import datetime, timezone

import pandas as pd

from .datos import RAIZ, cargar_config
from .estrategia import resumen
from .picks import cargar_historial


def _tabla(filas: list[dict], columnas: list[str]) -> str:
    if not filas:
        return "_Sin datos todavía._\n"
    def fmt(v):
        if v is None or (isinstance(v, float) and pd.isna(v)):
            return "—"
        return f"{v:,}" if isinstance(v, int) else str(v)
    out = "| " + " | ".join(columnas) + " |\n|" + "---|" * len(columnas) + "\n"
    for f in filas:
        out += "| " + " | ".join(fmt(f.get(c)) for c in columnas) + " |\n"
    return out


ENCAB = ["grupo", "apuestas", "aciertos_%", "cuota_media", "beneficio_u", "roi_%", "clv_%"]


def generar() -> None:
    cfg = cargar_config()
    hist = cargar_historial()
    ahora = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    md = [f"# Resultados del modelo\n\n_Actualizado automáticamente: {ahora}_\n"]

    md.append("""
## Cómo leer esto

- **Aciertos %**: cuántas apuestas se ganaron. *No* es la medida importante: apostar a favoritos da muchos aciertos y aun así pierde dinero.
- **ROI %**: ganancia por cada unidad apostada. Es lo que decide si el modelo sirve.
- **CLV %**: cuánto mejor fue nuestra cuota que la cuota justa de Pinnacle al cierre. Si es positivo de forma sostenida, hay ventaja real aunque el ROI tarde en notarse.
- Todas las apuestas son a 1 unidad fija.
""")

    # ------------------------------------------------------- en vivo
    md.append("\n## 1. Picks publicados (en vivo, verificables)\n")
    md.append("Cada pick se guardó en `picks/historial.csv` **antes** del partido. "
              "El historial de commits de GitHub muestra la fecha y hora exactas de publicación.\n\n")
    if len(hist):
        cal = hist[hist["estado"] == "calificado"].copy()
        for c in ["acierto", "beneficio", "clv", "cuota"]:
            cal[c] = pd.to_numeric(cal[c], errors="coerce")
        filas = [{"grupo": "Total", **resumen(cal)}]
        for liga, g in cal.groupby("liga"):
            filas.append({"grupo": liga, **resumen(g)})
        md.append(_tabla(filas, ENCAB))
        md.append(f"\nPendientes de jugarse: **{int((hist['estado'] == 'pendiente').sum())}**\n")
        ult = hist.tail(30).iloc[::-1]
        md.append("\n\n### Últimos 30 picks\n\n")
        md.append(_tabla(ult.to_dict("records"),
                         ["fecha", "liga", "local", "visitante", "apuesta", "cuota", "estado", "marcador", "beneficio"]))
    else:
        md.append("_Aún no hay picks publicados._\n")

    # ------------------------------------------------------ backtest
    ruta = RAIZ / "resultados" / "backtest.json"
    md.append("\n## 2. Backtest (simulación con datos pasados)\n\n")
    if ruta.exists():
        bt = json.loads(ruta.read_text(encoding="utf-8"))
        md.append(f"Periodo: **{bt['periodo']}** · Partidos evaluados: **{bt['partidos_evaluados']:,}**\n\n")
        pr = bt["precision_probabilidades"]
        md.append(f"Precisión de probabilidades (Brier, más bajo = mejor): mercado Pinnacle **{pr['mercado_pinnacle']}** "
                  f"vs. modelo Elo solo **{pr['modelo_elo_solo']}**.\n\n")
        for nombre, e in bt["estrategias"].items():
            md.append(f"### Estrategia `{nombre}`\n{e.get('descripcion', '')}\n\n")
            filas = [{"grupo": "Total", **e["total"]}]
            if "solo_ligas_con_cuota_previa" in e:
                filas.append({"grupo": "Solo ligas con cuota previa (más realista)", **e["solo_ligas_con_cuota_previa"]})
            for t, r in e.get("por_temporada", {}).items():
                filas.append({"grupo": f"Temporada {t}", **r})
            md.append(_tabla(filas, ENCAB))
            if e.get("por_liga"):
                md.append("\n<details><summary>Por liga</summary>\n\n")
                md.append(_tabla([{"grupo": l, **r} for l, r in e["por_liga"].items()], ENCAB))
                md.append("\n</details>\n\n")
        if bt.get("referencia_favoritos_cuota_hasta_1_40"):
            md.append("### Referencia: apostar siempre a favoritos muy claros (cuota ≤ 1,40)\n"
                      "Sirve para ver por qué un % alto de aciertos no significa ganar dinero.\n\n")
            md.append(_tabla([{"grupo": "Favoritos", **bt["referencia_favoritos_cuota_hasta_1_40"]}], ENCAB))
        md.append("\n**Advertencias del backtest:** las cuotas \"máximas\" vienen de muchas casas; no todas aceptan "
                  "clientes en tu país y las casas limitan a quien gana seguido. En las ligas extra solo hay cuotas de "
                  "cierre, así que su resultado es más optimista. Por eso lo que vale de verdad es la sección 1.\n")
    else:
        md.append("_Todavía no se ha ejecutado el backtest (pestaña Actions → \"Backtest\" → Run workflow)._\n")

    (RAIZ / "RESULTADOS.md").write_text("".join(md), encoding="utf-8")

    # ------------------------------------------------------ próximos
    pend = hist[hist["estado"] == "pendiente"] if len(hist) else hist
    px = [f"# Picks pendientes\n\n_Actualizado: {ahora}_\n\n",
          f"Estrategia: `{cfg['estrategia_publicada']}` · Ventaja mínima: {cfg['ventaja_minima']:.0%}\n\n",
          "**Cómo usarlo:** busca el partido en tu casa de apuestas. Solo tiene sentido si la cuota que te ofrecen "
          "es **igual o mayor** que `cuota_minima_apostar`. Si es menor, ya no hay valor: no apuestes.\n\n",
          "Horas en hora del Reino Unido (Colombia = UK − 5 h en invierno europeo, − 6 h en verano europeo).\n\n"]
    px.append(_tabla(pend.to_dict("records"),
                     ["fecha", "hora_uk", "nombre_liga", "local", "visitante", "apuesta",
                      "cuota", "cuota_justa", "cuota_minima_apostar", "ventaja"]) if len(pend) else "_No hay picks pendientes._\n")
    px.append("\nLa tabla completa de cuotas justas de todos los próximos partidos está en "
              "[`cuotas_justas_proximos.csv`](cuotas_justas_proximos.csv).\n")
    (RAIZ / "picks" / "PROXIMOS.md").write_text("".join(px), encoding="utf-8")
