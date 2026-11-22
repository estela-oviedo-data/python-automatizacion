"""
Reporte de gastos desde CSV
===========================
Lee un CSV con columnas fecha,categoria,descripcion,monto y genera un reporte
en Markdown con el total por categoría, el gasto más alto y el promedio diario.

Uso:
    python src/reporte_gastos.py data/gastos_ejemplo.csv
    python src/reporte_gastos.py data/gastos_ejemplo.csv --salida reporte.md
"""
import argparse
import csv
from collections import defaultdict
from datetime import date
from pathlib import Path


def leer_gastos(ruta: Path) -> list[dict]:
    """Lee el CSV y convierte cada fila a tipos correctos (fecha y número)."""
    gastos = []
    with open(ruta, encoding="utf-8", newline="") as archivo:
        for numero_fila, fila in enumerate(csv.DictReader(archivo), start=2):
            try:
                gastos.append({
                    "fecha": date.fromisoformat(fila["fecha"]),
                    "categoria": fila["categoria"].strip().capitalize(),
                    "descripcion": fila["descripcion"].strip(),
                    "monto": float(fila["monto"]),
                })
            except (ValueError, KeyError) as error:
                print(f"Aviso: fila {numero_fila} ignorada ({error})")
    return gastos


def resumir(gastos: list[dict]) -> dict:
    """Calcula los totales del reporte."""
    if not gastos:
        return {"total": 0, "por_categoria": {}, "mayor": None, "promedio_diario": 0}

    por_categoria = defaultdict(float)
    for g in gastos:
        por_categoria[g["categoria"]] += g["monto"]

    total = sum(g["monto"] for g in gastos)
    dias = (max(g["fecha"] for g in gastos) - min(g["fecha"] for g in gastos)).days + 1
    return {
        "total": round(total, 2),
        "por_categoria": dict(sorted(por_categoria.items(), key=lambda par: par[1], reverse=True)),
        "mayor": max(gastos, key=lambda g: g["monto"]),
        "promedio_diario": round(total / dias, 2),
    }


def a_markdown(resumen: dict) -> str:
    """Convierte el resumen en un reporte Markdown con una barra de texto por categoría."""
    lineas = ["# Reporte de gastos", "", f"**Total:** ${resumen['total']:,.2f}  ",
              f"**Promedio diario:** ${resumen['promedio_diario']:,.2f}", ""]
    if resumen["mayor"]:
        m = resumen["mayor"]
        lineas += [f"**Gasto más alto:** {m['descripcion']} (${m['monto']:,.2f}, {m['fecha']})", ""]
    lineas += ["| Categoría | Total | % | |", "|---|---:|---:|---|"]
    for categoria, monto in resumen["por_categoria"].items():
        porcentaje = monto / resumen["total"] * 100 if resumen["total"] else 0
        barra = "█" * round(porcentaje / 5)
        lineas.append(f"| {categoria} | ${monto:,.2f} | {porcentaje:.1f}% | {barra} |")
    return "\n".join(lineas) + "\n"


def main():
    parser = argparse.ArgumentParser(description="Genera un reporte de gastos a partir de un CSV.")
    parser.add_argument("csv", type=Path)
    parser.add_argument("--salida", type=Path, help="Archivo .md donde guardar el reporte")
    args = parser.parse_args()

    reporte = a_markdown(resumir(leer_gastos(args.csv)))
    if args.salida:
        args.salida.write_text(reporte, encoding="utf-8")
        print(f"Reporte guardado en {args.salida}")
    else:
        print(reporte)


if __name__ == "__main__":
    main()
