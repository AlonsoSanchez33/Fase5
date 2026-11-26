"""Pruebas básicas de los módulos académicos."""

import io
import unittest
from contextlib import redirect_stdout

from consulta_sdm630 import buscar_registro
from control_presion import simular_presion
from filtrado_termico import (
    filtrar_ruido_termico,
    filtrar_ruido_termico_optimizado,
)


class PruebasModulos(unittest.TestCase):
    """Comprueba resultados esperados y equivalencia del filtrado."""

    def test_registro_valido(self):
        direccion, registro = buscar_registro(" Voltaje L1 ")
        self.assertEqual(direccion, "0x00")
        self.assertEqual(registro["data_format"], "Float32")

    def test_registro_invalido(self):
        self.assertIsNone(buscar_registro("0xff")[1])

    def test_filtrado(self):
        datos = [110.5, 112.3, 115.8, 111.2, 118.4]
        self.assertEqual(
            filtrar_ruido_termico(datos),
            filtrar_ruido_termico_optimizado(datos),
        )
        self.assertEqual(filtrar_ruido_termico_optimizado([]), [])

    def test_presion_simulada(self):
        salida = io.StringIO()
        with redirect_stdout(salida):
            simular_presion()
        self.assertIn("Lectura 10:", salida.getvalue())


if __name__ == "__main__":
    unittest.main()
