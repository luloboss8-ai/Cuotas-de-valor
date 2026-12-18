"""Backtest honesto: para cada temporada, el modelo solo aprende de lo que
pasó ANTES de que empezara esa temporada."""
from __future__ import annotations

import json

import numpy as np
import pandas as pd

from .datos import RAIZ, cargar_config, cargar_historico
from .estrategia import buscar_valor, calificar, probabilidades, resumen
from .modelo import Calibrador, brier, calcular_elo, prob_sin_margen

TEMPORADAS_CALENTAMIENTO = 2  # el Elo necesita partidos para estabilizarse


def bloque(fecha: pd.Series) -> pd.Series:
    """Año en que arranca la temporada europea (julio a junio)."""
    return np.where(fecha.dt.month >= 7, fecha.dt.year, fecha.dt.year - 1)


def preparar(cfg: dict, datos: pd.DataFrame | None = None) -> pd.DataFrame:
    datos = cargar_historico(cfg) if datos is None else datos
    e = cfg["elo"]
    datos = datos.sort_values("fecha").reset_index(drop=True)
    datos["dif_elo"], _ = calcular_elo(datos, e["k"], e["ventaja_local"], e["regresion_entre_temporadas"])
    datos["bloque"] = bloque(datos["fecha"])
    return datos


def ejecutar(cfg: dict | None = None, datos: pd.DataFrame | None = None) -> dict:
    cfg = cfg or cargar_config()
    datos = preparar(cfg, datos)
    bloques = sorted(datos["bloque"].unique())[TEMPORADAS_CALENTAMIENTO:]
    jugados = datos[datos["res"].notna()]

    piezas = []
    for b in bloques:
        corte = pd.Timestamp(year=int(b), month=7, day=1)
        entreno = jugados[jugados["fecha"] < corte]
        prueba = jugados[(jugados["bloque"] == b)].dropna(subset=["pin_h", "pin_d", "pin_a"])
        if len(entreno) < 500 or prueba.empty:
            continue
        cal = Calibrador().ajustar(entreno["dif_elo"].to_numpy(), entreno["res"])
        p_mod = cal.predecir(prueba["dif_elo"].to_numpy())
        prueba = prueba.copy()
        prueba[["pm_h", "pm_d", "pm_a"]] = p_mod
        piezas.append(prueba)

    if not piezas:
        raise SystemExit("No hay suficientes datos para el backtest.")
    prueba = pd.concat(piezas)
    p_mod = prueba[["pm_h", "pm_d", "pm_a"]].to_numpy()
    p_mer = prob_sin_margen(prueba["pin_h"], prueba["pin_d"], prueba["pin_a"])

    salida = {
        "periodo": f"{prueba['fecha'].min():%Y-%m-%d} a {prueba['fecha'].max():%Y-%m-%d}",
        "partidos_evaluados": int(len(prueba)),
        "precision_probabilidades": {
            "mercado_pinnacle": round(brier(p_mer, prueba["res"]), 4),
            "modelo_elo_solo": round(brier(p_mod, prueba["res"]), 4),
        },
        "estrategias": {},
    }

    for nombre, est in cfg["estrategias"].items():
        prob = probabilidades(prueba, p_mod, est["peso_modelo"])
        ap = buscar_valor(prueba, prob, cfg)
        if ap.empty:
            salida["estrategias"][nombre] = {"descripcion": est["descripcion"], "total": resumen(pd.DataFrame({"acierto": []}))}
            continue
        ap = ap.join(prueba[["liga", "fecha", "bloque", "res", "pinc_h", "pinc_d", "pinc_a", "solo_cierre"]], on="idx")
        ap = calificar(ap)
        salida["estrategias"][nombre] = {
            "descripcion": est["descripcion"],
            "total": resumen(ap),
            "solo_ligas_con_cuota_previa": resumen(ap[~ap["solo_cierre"]]),
            "por_temporada": {f"{b}-{(b + 1) % 100:02d}": resumen(g) for b, g in ap.groupby("bloque")},
            "por_liga": {l: resumen(g) for l, g in ap.groupby("liga")},
        }

    # Referencia: apostar siempre al favorito muy claro (cuota <= 1.40).
    fav = []
    cuotas = prueba[["max_h", "max_d", "max_a"]].to_numpy(float)
    for i, idx in enumerate(prueba.index):
        j = int(np.nanargmin(cuotas[i])) if not np.isnan(cuotas[i]).all() else None
        if j is not None and cuotas[i, j] <= 1.40:
            fav.append({"idx": idx, "seleccion": "HDA"[j], "cuota": cuotas[i, j]})
    if fav:
        fav = pd.DataFrame(fav).join(prueba[["res", "pinc_h", "pinc_d", "pinc_a"]], on="idx")
        salida["referencia_favoritos_cuota_hasta_1_40"] = resumen(calificar(fav))

    (RAIZ / "resultados").mkdir(exist_ok=True)
    with open(RAIZ / "resultados" / "backtest.json", "w", encoding="utf-8") as f:
        json.dump(limpiar(salida), f, ensure_ascii=False, indent=2)
    return salida


def limpiar(o):
    """Convierte NaN y tipos de numpy a valores que JSON entiende."""
    if isinstance(o, dict):
        return {str(k): limpiar(v) for k, v in o.items()}
    if isinstance(o, (list, tuple)):
        return [limpiar(v) for v in o]
    if isinstance(o, (np.floating, float)):
        return None if np.isnan(o) else float(o)
    if isinstance(o, np.integer):
        return int(o)
    return o
