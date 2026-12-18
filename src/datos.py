"""Descarga y normaliza los datos de football-data.co.uk.

Todas las ligas terminan en una misma tabla con estas columnas:
    liga, temporada, fecha, hora, local, visitante, gl, gv, res,
    pin_h, pin_d, pin_a      -> cuotas Pinnacle antes del cierre
    max_h, max_d, max_a      -> mejor cuota del mercado antes del cierre
    pinc_h, pinc_d, pinc_a   -> cuotas Pinnacle de cierre (para medir CLV)
    solo_cierre              -> True si la liga solo trae cuotas de cierre
"""
from __future__ import annotations

import io
import json
import os
import time
from datetime import date
from pathlib import Path

import numpy as np
import pandas as pd
import requests

RAIZ = Path(__file__).resolve().parent.parent
COLUMNAS = [
    "liga", "temporada", "fecha", "hora", "local", "visitante", "gl", "gv", "res",
    "pin_h", "pin_d", "pin_a", "max_h", "max_d", "max_a",
    "pinc_h", "pinc_d", "pinc_a", "solo_cierre",
]


# Códigos de casas de apuestas tradicionales en los archivos de football-data.
CASAS = {"B365", "BW", "IW", "PS", "WH", "VC", "BV", "PP", "SKB", "BFD", "LB", "1XB", "CL", "BMGM", "BWIN"}


def cargar_config() -> dict:
    with open(RAIZ / "configuracion.json", encoding="utf-8") as f:
        return json.load(f)


# ---------------------------------------------------------------- descarga
def leer_csv(url: str) -> pd.DataFrame | None:
    """Descarga un CSV. Si existe la variable DATOS_LOCALES lo lee de disco (modo prueba)."""
    local = os.environ.get("DATOS_LOCALES")
    try:
        if local:
            nombre = url.split("://", 1)[-1].split("/", 1)[-1].replace("/", "_")
            ruta = Path(local) / nombre
            if not ruta.exists():
                return None
            contenido = ruta.read_bytes()
        else:
            for intento in range(3):
                r = requests.get(url, timeout=30, headers={"User-Agent": "cuotas-valor/1.0"})
                if r.status_code == 200:
                    break
                time.sleep(2 * (intento + 1))
            else:
                print(f"  aviso: no se pudo descargar {url} (HTTP {r.status_code})")
                return None
            contenido = r.content
        texto = contenido.decode("utf-8-sig", errors="replace")
        df = pd.read_csv(io.StringIO(texto), on_bad_lines="skip")
        df = df.dropna(axis=1, how="all")
        return df if len(df) else None
    except Exception as e:  # noqa: BLE001
        print(f"  aviso: error leyendo {url}: {e}")
        return None


def codigos_temporada(n: int, hoy: date | None = None) -> list[str]:
    """Últimas n temporadas en formato football-data, p. ej. '2526'."""
    hoy = hoy or date.today()
    inicio = hoy.year if hoy.month >= 7 else hoy.year - 1
    años = range(inicio - n + 1, inicio + 1)
    return [f"{a % 100:02d}{(a + 1) % 100:02d}" for a in años]


# ---------------------------------------------------------- normalización
def _col(df: pd.DataFrame, *candidatas: str) -> pd.Series:
    for c in candidatas:
        if c in df.columns:
            return pd.to_numeric(df[c], errors="coerce")
    return pd.Series(np.nan, index=df.index)


def _fechas(serie: pd.Series) -> pd.Series:
    return pd.to_datetime(serie.astype(str).str.strip(), dayfirst=True, format="mixed", errors="coerce")


def normalizar(df: pd.DataFrame, liga: str, temporada: str, solo_cierre: bool) -> pd.DataFrame:
    local = df["HomeTeam"] if "HomeTeam" in df.columns else df.get("Home")
    visit = df["AwayTeam"] if "AwayTeam" in df.columns else df.get("Away")
    if local is None or visit is None:
        return pd.DataFrame(columns=COLUMNAS)
    out = pd.DataFrame({
        "liga": liga,
        "temporada": temporada,
        "fecha": _fechas(df["Date"]),
        "hora": df["Time"].astype(str) if "Time" in df.columns else "",
        "local": local.astype(str).str.strip(),
        "visitante": visit.astype(str).str.strip(),
        "gl": _col(df, "FTHG", "HG"),
        "gv": _col(df, "FTAG", "AG"),
    })
    res = df["FTR"] if "FTR" in df.columns else df.get("Res")
    out["res"] = res.where(res.isin(["H", "D", "A"])) if res is not None else np.nan

    # Referencia "justa": Betfair Exchange (mercado de intercambio, margen mínimo).
    # Si no está, Pinnacle (la fuente dejó de publicarlo en 2025) y por último el promedio del mercado.
    for s, cs in (("h", "H"), ("d", "D"), ("a", "A")):
        pre_ref = _col(df, f"BFE{cs}").fillna(_col(df, f"PS{cs}", f"P{cs}")).fillna(_col(df, f"Avg{cs}"))
        cie_ref = _col(df, f"BFEC{cs}").fillna(_col(df, f"PSC{cs}")).fillna(_col(df, f"AvgC{cs}"))
        # Mejor cuota entre casas tradicionales (sin el exchange, que cobra comisión).
        casas_pre = [c for c in df.columns if c.endswith(cs) and c[:-1] in CASAS]
        casas_cie = [c for c in df.columns if c.endswith("C" + cs) and c[:-2] in CASAS]
        # Con menos de 3 casas en el archivo usamos la columna "Max" de la fuente.
        pre_max = (df[casas_pre].apply(pd.to_numeric, errors="coerce").max(axis=1).fillna(_col(df, f"Max{cs}"))
                   if len(casas_pre) >= 3 else _col(df, f"Max{cs}"))
        cie_max = (df[casas_cie].apply(pd.to_numeric, errors="coerce").max(axis=1).fillna(_col(df, f"MaxC{cs}"))
                   if len(casas_cie) >= 3 else _col(df, f"MaxC{cs}"))
        # Si no hay cuota previa (ligas extra), usamos la de cierre.
        out[f"pin_{s}"] = pre_ref.fillna(cie_ref)
        out[f"max_{s}"] = pre_max.fillna(cie_max)
        out[f"pinc_{s}"] = cie_ref
    sin_previas = bool(_col(df, "BFEH", "PSH", "PH", "AvgH").isna().all())
    out["solo_cierre"] = bool(solo_cierre or sin_previas)
    out = out.dropna(subset=["fecha"])
    return out[COLUMNAS]


# ------------------------------------------------------------ histórico
def cargar_historico(cfg: dict, hoy: date | None = None) -> pd.DataFrame:
    partes = []
    temporadas = codigos_temporada(cfg["temporadas_historicas"], hoy)
    print(f"Descargando temporadas {temporadas[0]} a {temporadas[-1]}...")
    for liga in cfg["ligas_principales"]:
        for t in temporadas:
            df = leer_csv(f"{cfg['url_base']}/mmz4281/{t}/{liga}.csv")
            if df is not None:
                partes.append(normalizar(df, liga, t, solo_cierre=False))
    año_min = int("20" + temporadas[0][:2])
    for liga in cfg.get("ligas_extra", {}):
        df = leer_csv(f"{cfg['url_base']}/new/{liga}.csv")
        if df is None or "Season" not in df.columns:
            continue
        año = pd.to_numeric(df["Season"].astype(str).str[:4], errors="coerce")
        df = df[año >= año_min]
        for temp, sub in df.groupby(df["Season"].astype(str)):
            partes.append(normalizar(sub, liga, temp, solo_cierre=True))
    if not partes:
        raise SystemExit("No se pudo descargar ningún dato. Revisa la conexión o la configuración.")
    datos = pd.concat(partes, ignore_index=True)
    datos = datos.sort_values(["fecha", "liga", "local"]).reset_index(drop=True)
    print(f"  {len(datos):,} partidos en {datos['liga'].nunique()} ligas")
    return datos


# ----------------------------------------------------- próximos partidos
def cargar_proximos(cfg: dict) -> pd.DataFrame:
    partes = []
    df = leer_csv(cfg["url_fixtures"])
    if df is not None and "Div" in df.columns:
        df = df[df["Div"].isin(cfg["ligas_principales"].keys())]
        for liga, sub in df.groupby("Div"):
            partes.append(normalizar(sub, liga, "proximos", solo_cierre=False))
    extra = cfg.get("ligas_extra", {})
    if extra and cfg.get("url_fixtures_extra"):
        df = leer_csv(cfg["url_fixtures_extra"])
        if df is not None and "Country" in df.columns:
            por_pais = {v: k for k, v in extra.items()}
            df = df[df["Country"].isin(por_pais)]
            for pais, sub in df.groupby("Country"):
                partes.append(normalizar(sub, por_pais[pais], "proximos", solo_cierre=False))
    if not partes:
        print("  aviso: no hay próximos partidos disponibles en este momento")
        return pd.DataFrame(columns=COLUMNAS)
    return pd.concat(partes, ignore_index=True)
