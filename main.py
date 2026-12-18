"""Punto de entrada.

    python -m src.main diario     -> publica picks nuevos, califica los jugados, actualiza reportes
    python -m src.main backtest   -> simula la estrategia con temporadas pasadas
"""
import sys

from . import backtest, picks, reporte


def main() -> None:
    orden = sys.argv[1] if len(sys.argv) > 1 else "diario"
    if orden == "diario":
        picks.ejecutar_diario()
    elif orden == "backtest":
        r = backtest.ejecutar()
        for nombre, e in r["estrategias"].items():
            print(f"  {nombre}: {backtest.limpiar(e['total'])}")
    else:
        raise SystemExit(f"Orden desconocida: {orden}. Usa 'diario' o 'backtest'.")
    reporte.generar()
    print("Listo.")


if __name__ == "__main__":
    main()
