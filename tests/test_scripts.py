"""
Pruebas con unittest (viene con Python, no hay que instalar nada).
Ejecutar desde la raíz del repositorio:
    python -m unittest discover -s tests -v
"""
import sys
import tempfile
import unittest
from pathlib import Path

# Permite importar los módulos de src/
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

import contrasenas  # noqa: E402
import organizador  # noqa: E402
import reporte_gastos  # noqa: E402

DATOS = Path(__file__).resolve().parent.parent / "data" / "gastos_ejemplo.csv"


class TestOrganizador(unittest.TestCase):
    def test_categoria_por_extension(self):
        self.assertEqual(organizador.categoria_de(Path("foto.PNG")), "Imagenes")
        self.assertEqual(organizador.categoria_de(Path("cv.pdf")), "Documentos")
        self.assertEqual(organizador.categoria_de(Path("raro.xyz")), "Otros")

    def test_organiza_y_no_pisa_archivos(self):
        with tempfile.TemporaryDirectory() as tmp:
            carpeta = Path(tmp)
            for nombre in ["a.jpg", "b.pdf", "c.mp3"]:
                (carpeta / nombre).write_text("x")
            (carpeta / "Imagenes").mkdir()
            (carpeta / "Imagenes" / "a.jpg").write_text("ya existía")

            resumen = organizador.organizar(carpeta)

            self.assertEqual(resumen, {"Imagenes": 1, "Documentos": 1, "Audio": 1})
            self.assertTrue((carpeta / "Imagenes" / "a (1).jpg").exists())
            self.assertTrue((carpeta / "Documentos" / "b.pdf").exists())

    def test_simular_no_mueve_nada(self):
        with tempfile.TemporaryDirectory() as tmp:
            archivo = Path(tmp) / "nota.txt"
            archivo.write_text("hola")
            organizador.organizar(Path(tmp), simular=True)
            self.assertTrue(archivo.exists())


class TestContrasenas(unittest.TestCase):
    def test_largo_y_variedad(self):
        clave = contrasenas.generar(20)
        self.assertEqual(len(clave), 20)
        self.assertTrue(any(c.isupper() for c in clave))
        self.assertTrue(any(c.isdigit() for c in clave))
        self.assertTrue(any(c in contrasenas.SIMBOLOS for c in clave))

    def test_rechaza_claves_cortas(self):
        with self.assertRaises(ValueError):
            contrasenas.generar(5)

    def test_evaluar(self):
        self.assertEqual(contrasenas.evaluar("abc")[1], "Muy débil")
        self.assertEqual(contrasenas.evaluar("Tr0mpeta-Azul-2026")[0], 5)


class TestReporteGastos(unittest.TestCase):
    def test_resumen_del_ejemplo(self):
        resumen = reporte_gastos.resumir(reporte_gastos.leer_gastos(DATOS))
        self.assertEqual(resumen["total"], 238650)
        self.assertEqual(next(iter(resumen["por_categoria"])), "Comida")  # la categoría más alta va primero
        self.assertEqual(resumen["mayor"]["descripcion"], "Supermercado")

    def test_markdown_tiene_tabla(self):
        md = reporte_gastos.a_markdown(reporte_gastos.resumir(reporte_gastos.leer_gastos(DATOS)))
        self.assertIn("| Categoría | Total | % | |", md)

    def test_lista_vacia(self):
        self.assertEqual(reporte_gastos.resumir([])["total"], 0)


if __name__ == "__main__":
    unittest.main()
