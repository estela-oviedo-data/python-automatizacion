# Documentación técnica — Python Automatización

## Objetivo
Tres scripts de automatización útiles en el día a día: organizador de archivos por tipo, generador/evaluador de contraseñas seguras y reporte de gastos desde un CSV.

## Estructura
```
src/organizador.py      # ordena archivos por tipo
src/contrasenas.py      # genera y evalúa contraseñas
src/reporte_gastos.py   # CSV -> reporte Markdown
data/gastos_ejemplo.csv # datos de prueba
tests/test_scripts.py   # 9 pruebas
```

## Conceptos aplicados
- Scripts de línea de comandos con `argparse`
- Archivos y carpetas con `pathlib` y `shutil`
- Lectura de CSV con `csv.DictReader`
- Diccionarios, `defaultdict` y `sorted` con `key`
- Seguridad: `secrets` en lugar de `random`
- Type hints y docstrings
- Tests con `unittest` y carpetas temporales

## Buenas prácticas aplicadas
- Código comentado en español explicando el *por qué*, no solo el *qué*.
- Funciones pequeñas con una sola responsabilidad.
- Pruebas automáticas que documentan el comportamiento esperado.
- Sin claves ni datos sensibles en el repositorio (`.gitignore`).
