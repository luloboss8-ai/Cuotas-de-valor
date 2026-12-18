"""Publica los picks del día ANTES de los partidos y califica los ya jugados.

El archivo picks/historial.csv es el registro verificable: cada fila queda
guardada en un commit de GitHub con fecha y hora, antes del partido.
Nunca se borran ni se editan picks ya publicados (solo se completa el resultado).
"""
from __future__ import annotations

from datetime import datetime, timezone
from zoneinfo import ZoneInfo

import numpy as np
import pandas as pd

from .datos import RAIZ, cargar_config, cargar_historico, cargar_proximos
from .estrategia import NOMBRES, buscar_valor, calificar, probabilidades
from .modelo import Calibrador, calcular_elo, prob_sin_margen

HISTORIAL = RAIZ / "picks" / "historial.csv"
CUOTAS_JUSTAS = RAIZ / "picks" / "cuotas_justas_proximos.csv"
LONDRES = ZoneInfo("Europe/London")  # football-data publica las horas en hora del Reino Unido
COLUMNAS_HIST = [
    "id", "publicado_utc", "estrategia", "liga", "nombre_liga", "fecha", "hora_uk",
    "local", "visitante", "seleccion", "apuesta", "cuota", "prob", "cuota_justa",
    "cuota_minima_apostar", "ventaja", "estado", "marcador", "acierto", "beneficio", "clv",
]


def _inicio(p) -> datetime:
    hora = str(p.hora) if isinstance(p.hora, str) and ":" in str(p.hora) else "12:00"
    h, m = (int(x) for x in hora.split(":")[:2])
    return p.fecha.to_pydatetime().replace(hour=h, minute=m, tzinfo=LONDRES)


def cargar_historial() -> pd.DataFrame:
    if HISTORIAL.exists():
        return pd.read_csv(HISTORIAL, dtype={"id": str, "marcador": str})
    return pd.DataFrame(columns=COLUMNAS_HIST)


def ejecutar_diario(cfg: dict | None = None, historico: pd.DataFrame | None = None,
                    proximos: pd.DataFrame | None = None, ahora: datetime | None = None) -> dict:
    cfg = cfg or cargar_config()
    ahora = ahora or datetime.now(timezone.utc)
    historico = cargar_historico(cfg) if historico is None else historico
    proximos = cargar_proximos(cfg) if proximos is None else proximos

    # 1) Elo con todo el histórico; los próximos partidos reciben la diferencia sin actualizar.
    todo = pd.concat([historico.sort_values("fecha"), proximos.sort_values("fecha")], ignore_index=True)
    e = cfg["elo"]
    todo["dif_elo"], _ = calcular_elo(todo, e["k"], e["ventaja_local"], e["regresion_entre_temporadas"])
    jugados = todo[todo["res"].notna()]
    futuros = todo[todo["temporada"] == "proximos"].copy()

    # 2) Calibrar con todo lo ya jugado.
    cal = Calibrador().ajustar(jugados["dif_elo"].to_numpy(), jugados["res"])

    hist = cargar_historial()
    nuevos = pd.DataFrame(columns=COLUMNAS_HIST)
    if not futuros.empty:
        futuros["inicio"] = [_inicio(p) for p in futuros.itertuples()]
        futuros = futuros[futuros["inicio"] > ahora].dropna(subset=["pin_h", "pin_d", "pin_a"])
    if not futuros.empty:
        p_mod = cal.predecir(futuros["dif_elo"].to_numpy())
        guardar_cuotas_justas(futuros, p_mod, cfg)
        nombre_est = cfg["estrategia_publicada"]
        est = cfg["estrategias"][nombre_est]
        prob = probabilidades(futuros, p_mod, est["peso_modelo"])
        ap = buscar_valor(futuros, prob, cfg)
        if not ap.empty:
            ap = ap.join(futuros[["liga", "fecha", "hora", "local", "visitante"]], on="idx")
            nombres = {**cfg["ligas_principales"], **cfg.get("ligas_extra", {})}
            nuevos = pd.DataFrame({
                "id": ap["fecha"].dt.strftime("%Y%m%d") + "-" + ap["liga"] + "-" + ap["local"] + "-" + ap["visitante"] + "-" + ap["seleccion"],
                "publicado_utc": ahora.strftime("%Y-%m-%d %H:%M"),
                "estrategia": nombre_est,
                "liga": ap["liga"],
                "nombre_liga": ap["liga"].map(nombres),
                "fecha": ap["fecha"].dt.strftime("%Y-%m-%d"),
                "hora_uk": ap["hora"],
                "local": ap["local"],
                "visitante": ap["visitante"],
                "seleccion": ap["seleccion"],
                "apuesta": ap["seleccion"].map(NOMBRES),
                "cuota": ap["cuota"],
                "prob": ap["prob"],
                "cuota_justa": ap["cuota_justa"],
                "cuota_minima_apostar": ap["cuota_minima_apostar"],
                "ventaja": ap["ventaja"],
                "estado": "pendiente",
            })
            # Solo se agregan picks nuevos: el primero publicado es el que cuenta.
            nuevos = nuevos[~nuevos["id"].isin(hist["id"])]
            # Un partido no puede recibir un segundo pick con otra selección.
            partido = nuevos["id"].str.rsplit("-", n=1).str[0]
            ya = hist["id"].astype(str).str.rsplit("-", n=1).str[0]
            nuevos = nuevos[~partido.isin(ya)]
    hist = pd.concat([hist, nuevos], ignore_index=True) if len(nuevos) else hist

    # 3) Calificar picks pendientes con los resultados descargados.
    hist = calificar_pendientes(hist, historico)

    HISTORIAL.parent.mkdir(exist_ok=True)
    hist[COLUMNAS_HIST].to_csv(HISTORIAL, index=False)
    print(f"  picks nuevos publicados: {len(nuevos)} | total en historial: {len(hist)}")
    return {"nuevos": nuevos, "historial": hist}


def calificar_pendientes(hist: pd.DataFrame, historico: pd.DataFrame) -> pd.DataFrame:
    if hist.empty:
        return hist
    hist = hist.copy()
    res = historico[historico["res"].notna()].copy()
    res["clave"] = res["fecha"].dt.strftime("%Y-%m-%d") + "|" + res["liga"] + "|" + res["local"] + "|" + res["visitante"]
    res = res.drop_duplicates("clave").set_index("clave")
    clave = hist["fecha"].astype(str) + "|" + hist["liga"] + "|" + hist["local"] + "|" + hist["visitante"]
    pend = (hist["estado"] == "pendiente") & clave.isin(res.index)
    if not pend.any():
        return hist
    sub = hist.loc[pend, ["seleccion", "cuota"]].copy()
    r = res.loc[clave[pend]]
    for c in ["res", "pinc_h", "pinc_d", "pinc_a"]:
        sub[c] = r[c].to_numpy()
    cal = calificar(sub)
    hist.loc[pend, "acierto"] = cal["acierto"].to_numpy()
    hist.loc[pend, "beneficio"] = cal["beneficio"].round(2).to_numpy()
    hist.loc[pend, "clv"] = cal["clv"].round(4).to_numpy()
    hist.loc[pend, "marcador"] = [f"{int(a)}-{int(b)}" for a, b in zip(r["gl"], r["gv"])]
    hist.loc[pend, "estado"] = "calificado"
    return hist


def guardar_cuotas_justas(futuros: pd.DataFrame, p_mod: np.ndarray, cfg: dict) -> None:
    """Tabla con la cuota justa de cada resultado: sirve para comparar con tu casa de apuestas."""
    est = cfg["estrategias"][cfg["estrategia_publicada"]]
    prob = probabilidades(futuros, p_mod, est["peso_modelo"])
    p_mer = prob_sin_margen(futuros["pin_h"], futuros["pin_d"], futuros["pin_a"])
    t = pd.DataFrame({
        "fecha": futuros["fecha"].dt.strftime("%Y-%m-%d").to_numpy(),
        "hora_uk": futuros["hora"].to_numpy(),
        "liga": futuros["liga"].to_numpy(),
        "local": futuros["local"].to_numpy(),
        "visitante": futuros["visitante"].to_numpy(),
    })
    for j, (s, n) in enumerate((("h", "local"), ("d", "empate"), ("a", "visitante"))):
        t[f"prob_{n}_%"] = (100 * prob[:, j]).round(1)
        t[f"cuota_justa_{n}"] = (1 / prob[:, j]).round(2)
        t[f"apostar_si_cuota_{n}_>="] = ((1 + cfg["ventaja_minima"]) / prob[:, j]).round(2)
        t[f"modelo_elo_{n}_%"] = (100 * p_mod[:, j]).round(1)
        t[f"mercado_{n}_%"] = (100 * p_mer[:, j]).round(1)
    t.sort_values(["fecha", "hora_uk", "liga"]).to_csv(CUOTAS_JUSTAS, index=False)
