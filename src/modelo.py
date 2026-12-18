"""Modelo de probabilidades.

1) Elo: cada equipo tiene una puntuación que sube al ganar y baja al perder.
   Solo usa información anterior a cada partido, así que no hace trampa.
2) Calibración: convierte la diferencia de Elo en probabilidades de
   local / empate / visitante, aprendiendo de partidos ya jugados.
3) Mercado: convierte las cuotas de Pinnacle en probabilidades quitando el margen.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

RESULTADOS = ["H", "D", "A"]  # local, empate, visitante


# ------------------------------------------------------------------ Elo
def calcular_elo(partidos: pd.DataFrame, k: float, ventaja_local: float,
                 regresion: float) -> tuple[pd.Series, dict]:
    """Devuelve la diferencia de Elo antes de cada partido y el Elo final de cada equipo.

    `partidos` debe venir ordenado por fecha. Los partidos sin resultado
    (futuros) reciben su diferencia pero no actualizan el Elo.
    """
    elo: dict[str, float] = {}
    temporada_de: dict[str, str] = {}
    difs = np.full(len(partidos), np.nan)

    for i, p in enumerate(partidos.itertuples(index=False)):
        kl, kv = f"{p.liga}|{p.local}", f"{p.liga}|{p.visitante}"
        for clave in (kl, kv):
            if clave not in elo:
                # Equipo nuevo (p. ej. recién ascendido): empieza algo por debajo de la media.
                de_liga = [v for c, v in elo.items() if c.startswith(p.liga + "|")]
                elo[clave] = (np.mean(de_liga) - 50) if de_liga else 1500.0
                temporada_de[clave] = p.temporada
            elif temporada_de[clave] != p.temporada and p.temporada != "proximos":
                # Nueva temporada: acercar el Elo a la media (plantillas cambian).
                elo[clave] = 1500 + regresion * (elo[clave] - 1500)
                temporada_de[clave] = p.temporada

        dif = elo[kl] + ventaja_local - elo[kv]
        difs[i] = dif
        if p.res in ("H", "D", "A") and not np.isnan(p.gl) and not np.isnan(p.gv):
            esperado = 1 / (1 + 10 ** (-dif / 400))
            real = {"H": 1.0, "D": 0.5, "A": 0.0}[p.res]
            margen = abs(p.gl - p.gv)
            mult = 1.0 if margen <= 1 else (1.5 if margen == 2 else (11 + margen) / 8)
            cambio = k * mult * (real - esperado)
            elo[kl] += cambio
            elo[kv] -= cambio

    return pd.Series(difs, index=partidos.index), elo


# ------------------------------------------------------- calibración
class Calibrador:
    """Regresión logística multinomial pequeña: diferencia de Elo -> (P local, P empate, P visitante)."""

    def __init__(self):
        self.w = np.zeros((3, 3))

    @staticmethod
    def _x(dif: np.ndarray) -> np.ndarray:
        d = np.asarray(dif, dtype=float) / 400
        return np.column_stack([np.ones_like(d), d, d ** 2])

    def ajustar(self, dif: np.ndarray, res: pd.Series, iteraciones: int = 800, paso: float = 0.5):
        x = self._x(dif)
        y = np.zeros((len(res), 3))
        y[np.arange(len(res)), pd.Categorical(res, categories=RESULTADOS).codes] = 1
        w = np.zeros((3, 3))
        for _ in range(iteraciones):
            p = self._softmax(x @ w)
            w -= paso * x.T @ (p - y) / len(x)
        self.w = w
        return self

    def predecir(self, dif: np.ndarray) -> np.ndarray:
        return self._softmax(self._x(dif) @ self.w)

    @staticmethod
    def _softmax(z: np.ndarray) -> np.ndarray:
        z = z - z.max(axis=1, keepdims=True)
        e = np.exp(z)
        return e / e.sum(axis=1, keepdims=True)


# ------------------------------------------------------------- mercado
def prob_sin_margen(c_h, c_d, c_a) -> np.ndarray:
    """Convierte 3 cuotas en probabilidades que suman 1 (quita el margen de la casa)."""
    inv = np.column_stack([1 / np.asarray(c_h, float), 1 / np.asarray(c_d, float), 1 / np.asarray(c_a, float)])
    return inv / inv.sum(axis=1, keepdims=True)


def brier(prob: np.ndarray, res: pd.Series) -> float:
    """Error cuadrático de las probabilidades (más bajo = mejor)."""
    y = np.zeros_like(prob)
    y[np.arange(len(res)), pd.Categorical(res, categories=RESULTADOS).codes] = 1
    return float(np.mean(np.sum((prob - y) ** 2, axis=1)))
