"""Genera datos FALSOS con el mismo formato de football-data.co.uk para probar
el proyecto sin internet. Uso:

    python herramientas/generar_datos_prueba.py /tmp/datos_prueba
    DATOS_LOCALES=/tmp/datos_prueba python -m src.main backtest
"""
import sys
from datetime import date, timedelta
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from src.datos import codigos_temporada  # noqa: E402

rng = np.random.default_rng(7)


def probs(fl, fv):
    """Probabilidades 1X2 reales a partir de goles esperados (Poisson)."""
    g = np.arange(10)
    from math import factorial
    pl = np.exp(-fl) * fl ** g / np.array([factorial(int(x)) for x in g])
    pv = np.exp(-fv) * fv ** g / np.array([factorial(int(x)) for x in g])
    m = np.outer(pl, pv)
    return np.array([np.tril(m, -1).sum(), np.trace(m), np.triu(m, 1).sum()])


def cuotas(p, margen, ruido):
    q = p * np.exp(rng.normal(0, ruido, 3))
    q = q / q.sum() * (1 + margen)
    return np.round(1 / q, 2)


def temporada(equipos, fuerza, inicio, fin, con_cuotas_previas=True):
    filas = []
    pares = [(a, b) for a in equipos for b in equipos if a != b]
    rng.shuffle(pares)
    dias = (fin - inicio).days
    for i, (a, b) in enumerate(pares):
        f = inicio + timedelta(days=int(i / len(pares) * dias))
        fl, fv = np.exp(0.25 + fuerza[a] - fuerza[b]), np.exp(0.05 + fuerza[b] - fuerza[a])
        p = probs(fl, fv)
        gl, gv = rng.poisson(fl), rng.poisson(fv)
        pin = cuotas(p, 0.025, 0.04)
        pinc = cuotas(p, 0.025, 0.025)
        mx = np.max([cuotas(p, 0.06, 0.06) for _ in range(8)] + [pin], axis=0)
        mxc = np.max([cuotas(p, 0.06, 0.06) for _ in range(8)] + [pinc], axis=0)
        av = cuotas(p, 0.06, 0.02)
        filas.append(dict(Date=f.strftime("%d/%m/%Y"), Time="15:00", HomeTeam=a, AwayTeam=b,
                          FTHG=gl, FTAG=gv, FTR="H" if gl > gv else ("D" if gl == gv else "A"),
                          PSH=pin[0], PSD=pin[1], PSA=pin[2], MaxH=mx[0], MaxD=mx[1], MaxA=mx[2],
                          AvgH=av[0], AvgD=av[1], AvgA=av[2],
                          PSCH=pinc[0], PSCD=pinc[1], PSCA=pinc[2], MaxCH=mxc[0], MaxCD=mxc[1], MaxCA=mxc[2]))
        fuerza[a] += rng.normal(0, 0.01)
        fuerza[b] += rng.normal(0, 0.01)
    return pd.DataFrame(filas)


def main(destino: str):
    out = Path(destino)
    out.mkdir(parents=True, exist_ok=True)
    hoy = date(2026, 12, 18)
    temps = codigos_temporada(6, hoy)
    fixtures = []
    for liga in ["E0", "SP1", "N1"]:
        equipos = [f"{liga}_Equipo{i:02d}" for i in range(18)]
        fuerza = {e: rng.normal(0, 0.35) for e in equipos}
        for t in temps:
            y = 2000 + int(t[:2])
            ini, fin = date(y, 8, 10), date(y + 1, 5, 20)
            df = temporada(equipos, fuerza, ini, fin)
            if t == temps[-1]:  # temporada actual: jugada hasta el 15 de diciembre
                df["_f"] = pd.to_datetime(df["Date"], dayfirst=True)
                futuros = df[df["_f"] > pd.Timestamp(2026, 12, 15)].head(9).copy()
                df = df[df["_f"] <= pd.Timestamp(2026, 12, 15)].drop(columns="_f")
                futuros["Date"] = [(hoy + timedelta(days=1 + i % 3)).strftime("%d/%m/%Y") for i in range(len(futuros))]
                futuros = futuros.drop(columns=["_f", "FTHG", "FTAG", "FTR", "PSCH", "PSCD", "PSCA", "MaxCH", "MaxCD", "MaxCA"])
                futuros.insert(0, "Div", liga)
                fixtures.append(futuros)
            df.insert(0, "Div", liga)
            df.to_csv(out / f"mmz4281_{t}_{liga}.csv", index=False)
    pd.concat(fixtures).to_csv(out / "fixtures.csv", index=False)

    # Liga extra (solo cuotas de cierre, formato distinto)
    equipos = [f"ARG_Equipo{i:02d}" for i in range(16)]
    fuerza = {e: rng.normal(0, 0.3) for e in equipos}
    partes = []
    for y in range(2021, 2027):
        df = temporada(equipos, fuerza, date(y, 2, 1), date(y, 11, 30))
        partes.append(pd.DataFrame({"Country": "Argentina", "League": "Liga Profesional", "Season": y,
                                    "Date": df["Date"], "Time": df["Time"], "Home": df["HomeTeam"],
                                    "Away": df["AwayTeam"], "HG": df["FTHG"], "AG": df["FTAG"], "Res": df["FTR"],
                                    "PSCH": df["PSCH"], "PSCD": df["PSCD"], "PSCA": df["PSCA"],
                                    "MaxCH": df["MaxCH"], "MaxCD": df["MaxCD"], "MaxCA": df["MaxCA"]}))
    pd.concat(partes).to_csv(out / "new_ARG.csv", index=False)
    print(f"Datos de prueba en {out}")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "/tmp/datos_prueba")
