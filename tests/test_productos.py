import unittest

from modelo.producto_control import ProductoControl
from modelo.control_plagas import ControlPlagas
from modelo.control_fertilizantes import ControlFertilizantes
from modelo.antibiotico import Antibiotico


class TestControlPlagas(unittest.TestCase):

    def test_crear_control_plagas(self):
        plaga = ControlPlagas("ICA-1234", "Lorsban", 15, 45000, 21)
        self.assertEqual(plaga.nombre, "Lorsban")
        self.assertEqual(plaga.periodo_carencia, 21)

    def test_control_plagas_hereda_de_producto_control(self):
        plaga = ControlPlagas("ICA-1234", "Lorsban", 15, 45000, 21)
        self.assertIsInstance(plaga, ProductoControl)
        # el atributo registro_ica viene de la clase padre
        self.assertEqual(plaga.registro_ica, "ICA-1234")

    def test_control_plagas_sin_periodo_carencia(self):
        with self.assertRaises(ValueError):
            ControlPlagas("ICA-1234", "Lorsban", 15, 45000, None)

    def test_control_plagas_sin_registro_ica(self):
        with self.assertRaises(ValueError):
            ControlPlagas("", "Lorsban", 15, 45000, 21)


class TestControlFertilizantes(unittest.TestCase):

    def test_crear_fertilizante(self):
        fert = ControlFertilizantes("ICA-5678", "Triple 15", 30, 98000, "2026-11-20")
        self.assertEqual(fert.fecha_ultima_aplicacion, "2026-11-20")
        self.assertEqual(fert.frecuencia_aplicacion, 30)

    def test_fertilizante_hereda_de_producto_control(self):
        fert = ControlFertilizantes("ICA-5678", "Triple 15", 30, 98000, "2026-11-20")
        self.assertIsInstance(fert, ProductoControl)

    def test_fertilizante_sin_fecha(self):
        with self.assertRaises(ValueError):
            ControlFertilizantes("ICA-5678", "Triple 15", 30, 98000, "")

    def test_fertilizante_valor_negativo(self):
        with self.assertRaises(ValueError):
            ControlFertilizantes("ICA-5678", "Triple 15", 30, -100, "2026-11-20")


class TestAntibiotico(unittest.TestCase):

    def test_crear_antibiotico(self):
        anti = Antibiotico("Oxitetraciclina", 500, "Bovinos", 32000)
        self.assertEqual(anti.tipo_animal, "Bovinos")
        self.assertEqual(anti.obtener_precio(), 32000)

    def test_dosis_fuera_de_rango(self):
        with self.assertRaises(ValueError):
            Antibiotico("Oxitetraciclina", 300, "Bovinos", 32000)
        with self.assertRaises(ValueError):
            Antibiotico("Oxitetraciclina", 700, "Bovinos", 32000)

    def test_tipo_animal_no_valido(self):
        with self.assertRaises(ValueError):
            Antibiotico("Oxitetraciclina", 500, "Gallinas", 32000)

    def test_antibiotico_sin_nombre(self):
        with self.assertRaises(ValueError):
            Antibiotico("", 500, "Porcinos", 32000)


if __name__ == "__main__":
    unittest.main()
