import unittest

from modelo.factura import Factura
from modelo.control_plagas import ControlPlagas
from modelo.control_fertilizantes import ControlFertilizantes
from modelo.antibiotico import Antibiotico


class TestFactura(unittest.TestCase):

    def setUp(self):
        # setUp se ejecuta antes de cada prueba
        self.factura = Factura("2026-12-01")
        self.plaga = ControlPlagas("ICA-1234", "Lorsban", 15, 45000, 21)
        self.fert = ControlFertilizantes("ICA-5678", "Triple 15", 30, 98000, "2026-11-20")
        self.anti = Antibiotico("Oxitetraciclina", 500, "Bovinos", 32000)

    def test_factura_nueva_sin_productos(self):
        self.assertEqual(len(self.factura.productos), 0)
        self.assertEqual(self.factura.valor_total, 0)

    def test_agregar_productos(self):
        self.factura.agregar_producto(self.plaga)
        self.factura.agregar_producto(self.fert)
        self.factura.agregar_producto(self.anti)
        self.assertEqual(len(self.factura.productos), 3)

    def test_valor_total(self):
        self.factura.agregar_producto(self.plaga)
        self.factura.agregar_producto(self.fert)
        self.factura.agregar_producto(self.anti)
        # 45000 + 98000 + 32000
        self.assertEqual(self.factura.valor_total, 175000)

    def test_factura_sin_fecha(self):
        with self.assertRaises(ValueError):
            Factura("")

    def test_agregar_producto_vacio(self):
        with self.assertRaises(ValueError):
            self.factura.agregar_producto(None)


if __name__ == "__main__":
    unittest.main()
