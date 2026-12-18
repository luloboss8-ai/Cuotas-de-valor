"""Detecta apuestas de valor: cuando la mejor cuota disponible paga más
de lo que dice nuestra probabilidad estimada."""
from __future__ import annotations

import numpy as np
import pandas as pd

from .modelo import prob_sin_margen

NOMBRES = {"H": "Local", "D": "Empate", "A": "Visitante"}
SUF = {"H": "h", "D": "d", "A": "a"}


def probabilidades(partidos: pd.DataFrame, p_modelo: np.ndarray | None, peso_modelo: float) -> np.ndarray:
    p_mercado = prob_sin_margen(partidos["pin_h"], partidos["pin_d"], partidos["pin_a"])
    if p_modelo is None or peso_modelo <= 0:
        return p_mercado
    return peso_modelo * p_modelo + (1 - peso_modelo) * p_mercado


def buscar_valor(partidos: pd.DataFrame, prob: np.ndarray, cfg: dict) -> pd.DataFrame:
    """Devuelve como máximo una apuesta por partido: la de mayor ventaja que cumpla los filtros."""
    filas = []
    cuotas = partidos[["max_h", "max_d", "max_a"]].to_numpy(float)
    ventaja = prob * cuotas - 1
    for i, (idx, p) in enumerate(partidos.iterrows()):
        mejor = None
        for j, r in enumerate(("H", "D", "A")):
            c, v = cuotas[i, j], ventaja[i, j]
            if np.isnan(c) or np.isnan(v):
                continue
            if not (cfg["cuota_minima"] <= c <= cfg["cuota_maxima"]):
                continue
            if v >= cfg["ventaja_minima"] and (mejor is None or v > mejor[2]):
                mejor = (r, c, v, prob[i, j])
        if mejor:
            r, c, v, pr = mejor
            filas.append({
                "idx": idx,
                "seleccion": r,
                "cuota": round(float(c), 2),
                "prob": round(float(pr), 4),
                "cuota_justa": round(1 / float(pr), 2),
                "cuota_minima_apostar": round((1 + cfg["ventaja_minima"]) / float(pr), 2),
                "ventaja": round(float(v), 4),
            })
    return pd.DataFrame(filas)


def calificar(apuestas: pd.DataFrame) -> pd.DataFrame:
    """Añade ganó/perdió, beneficio a 1 unidad y CLV contra el cierre de Pinnacle.

    Requiere columnas: seleccion, cuota, res, pinc_h, pinc_d, pinc_a.
    """
    a = apuestas.copy()
    a["acierto"] = (a["seleccion"] == a["res"]).astype(float)
    a.loc[a["res"].isna(), "acierto"] = np.nan
    a["beneficio"] = np.where(a["acierto"] == 1, a["cuota"] - 1, -1.0)
    a.loc[a["acierto"].isna(), "beneficio"] = np.nan

    cierre = prob_sin_margen(a["pinc_h"], a["pinc_d"], a["pinc_a"])
    col = a["seleccion"].map({"H": 0, "D": 1, "A": 2}).to_numpy()
    p_cierre = cierre[np.arange(len(a)), col] if len(a) else np.array([])
    # CLV > 0: conseguiste mejor precio que la "cuota justa" al cierre del mercado.
    a["clv"] = a["cuota"].to_numpy() * p_cierre - 1
    return a


def resumen(a: pd.DataFrame) -> dict:
    j = a.dropna(subset=["acierto"])
    n = len(j)
    if n == 0:
        return {"apuestas": 0, "aciertos_%": np.nan, "cuota_media": np.nan,
                "beneficio_u": 0.0, "roi_%": np.nan, "clv_%": np.nan}
    return {
        "apuestas": n,
        "aciertos_%": round(100 * j["acierto"].mean(), 1),
        "cuota_media": round(j["cuota"].mean(), 2),
        "beneficio_u": round(j["beneficio"].sum(), 1),
        "roi_%": round(100 * j["beneficio"].sum() / n, 1),
        "clv_%": round(100 * j["clv"].mean(), 1) if j["clv"].notna().any() else np.nan,
    }
