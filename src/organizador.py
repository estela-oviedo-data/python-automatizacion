"""
Organizador de archivos
=======================
Ordena una carpeta desordenada (por ejemplo, Descargas) moviendo cada archivo
a una subcarpeta según su tipo: Imagenes, Documentos, Videos, etc.

Uso:
    python src/organizador.py RUTA_DE_LA_CARPETA --simular   # solo muestra qué haría
    python src/organizador.py RUTA_DE_LA_CARPETA             # mueve los archivos de verdad
"""
import argparse
import shutil
from pathlib import Path

# Diccionario: nombre de carpeta -> extensiones que van ahí
CATEGORIAS = {
    "Imagenes": {".jpg", ".jpeg", ".png", ".gif", ".webp", ".svg"},
    "Documentos": {".pdf", ".docx", ".doc", ".txt", ".md", ".pptx", ".odt"},
    "Hojas_de_calculo": {".xlsx", ".xls", ".csv"},
    "Videos": {".mp4", ".mov", ".avi", ".mkv"},
    "Audio": {".mp3", ".wav", ".ogg", ".m4a"},
    "Comprimidos": {".zip", ".rar", ".7z", ".tar", ".gz"},
    "Codigo": {".py", ".js", ".html", ".css", ".sql", ".json", ".ipynb"},
}


def categoria_de(archivo: Path) -> str:
    """Devuelve el nombre de la categoría según la extensión del archivo."""
    extension = archivo.suffix.lower()
    for categoria, extensiones in CATEGORIAS.items():
        if extension in extensiones:
            return categoria
    return "Otros"


def destino_libre(destino: Path) -> Path:
    """Si ya existe un archivo con ese nombre, agrega (1), (2)... para no pisarlo."""
    if not destino.exists():
        return destino
    contador = 1
    while True:
        candidato = destino.with_name(f"{destino.stem} ({contador}){destino.suffix}")
        if not candidato.exists():
            return candidato
        contador += 1


def organizar(carpeta: Path, simular: bool = False) -> dict:
    """
    Mueve los archivos de `carpeta` a subcarpetas por categoría.
    Devuelve un resumen {categoria: cantidad_de_archivos}.
    """
    if not carpeta.is_dir():
        raise NotADirectoryError(f"No existe la carpeta: {carpeta}")

    resumen = {}
    for archivo in sorted(carpeta.iterdir()):
        if not archivo.is_file() or archivo.name.startswith("."):
            continue  # salteamos carpetas y archivos ocultos
        categoria = categoria_de(archivo)
        destino = destino_libre(carpeta / categoria / archivo.name)
        resumen[categoria] = resumen.get(categoria, 0) + 1

        if simular:
            print(f"[simulación] {archivo.name}  ->  {categoria}/")
        else:
            destino.parent.mkdir(exist_ok=True)
            shutil.move(str(archivo), str(destino))
            print(f"Movido: {archivo.name}  ->  {categoria}/")
    return resumen


def main():
    parser = argparse.ArgumentParser(description="Ordena archivos en subcarpetas según su tipo.")
    parser.add_argument("carpeta", type=Path, help="Carpeta a organizar")
    parser.add_argument("--simular", action="store_true", help="Muestra los cambios sin mover nada")
    args = parser.parse_args()

    resumen = organizar(args.carpeta, args.simular)
    print("\nResumen:")
    for categoria, cantidad in sorted(resumen.items()):
        print(f"  {categoria:<18} {cantidad} archivo(s)")


if __name__ == "__main__":
    main()
