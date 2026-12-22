# Python Automatización

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white&style=for-the-badge)

Tres scripts de automatización útiles en el día a día: organizador de archivos por tipo, generador/evaluador de contraseñas seguras y reporte de gastos desde un CSV.

![Captura](images/captura-escritorio.png)

## 🛠️ Tecnologías

- Python 3.10+
- argparse
- pathlib
- csv
- secrets
- unittest

## ▶️ Cómo ejecutarlo

Solo usa la biblioteca estándar: no hay que instalar nada.

```bash
# Organizar una carpeta (primero en modo simulación)
python src/organizador.py C:/Users/TU_USUARIO/Downloads --simular

# Generar 3 contraseñas de 20 caracteres
python src/contrasenas.py --largo 20 --cantidad 3

# Reporte de gastos
python src/reporte_gastos.py data/gastos_ejemplo.csv --salida reporte.md

# Pruebas
python -m unittest discover -s tests -v
```

## 🧠 Lo que practiqué

- Scripts de línea de comandos con `argparse`
- Archivos y carpetas con `pathlib` y `shutil`
- Lectura de CSV con `csv.DictReader`
- Diccionarios, `defaultdict` y `sorted` con `key`
- Seguridad: `secrets` en lugar de `random`
- Type hints y docstrings
- Tests con `unittest` y carpetas temporales

## 📁 Estructura

```
src/organizador.py      # ordena archivos por tipo
src/contrasenas.py      # genera y evalúa contraseñas
src/reporte_gastos.py   # CSV -> reporte Markdown
data/gastos_ejemplo.csv # datos de prueba
tests/test_scripts.py   # 9 pruebas
docs/                   # documentación
images/                 # capturas
version_history/        # historial de cambios
```

## 🚀 Próximas mejoras

- [ ] Programar el organizador con el Programador de tareas de Windows
- [ ] Exportar el reporte a Excel con openpyxl
- [ ] Interfaz gráfica con Tkinter

## 👩‍💻 Autora

**Estela Oviedo Cortez** — Desarrolladora Full Stack en formación.
[LinkedIn](https://www.linkedin.com/in/estela-oviedo-cortez-796303228) · [GitHub](https://github.com/estela-oviedo-data)

## 📄 Licencia

MIT. Ver [LICENSE](LICENSE).
