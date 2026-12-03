import unittest

from modelo.cliente import Cliente
from modelo.factura import Factura
from modelo.antibiotico import Antibiotico


class TestCliente(unittest.TestCase):

    def test_crear_cliente(self):
        cliente = Cliente("Sara Lopez", "1088123456")
        self.assertEqual(cliente.nombre, "Sara Lopez")
        self.assertEqual(cliente.cedula, "1088123456")
        self.assertEqual(len(cliente.facturas), 0)

    def test_cliente_con_varias_facturas(self):
        cliente = Cliente("Sara Lopez", "1088123456")
        factura1 = Factura("2026-11-01")
        factura2 = Factura("2026-12-01")
        cliente.agregar_factura(factura1)
        cliente.agregar_factura(factura2)
        self.assertEqual(len(cliente.facturas), 2)

    def test_historial_guarda_las_facturas_con_productos(self):
        cliente = Cliente("Sara Lopez", "1088123456")
        factura = Factura("2026-12-01")
        factura.agregar_producto(Antibiotico("Penicilina", 450, "Porcinos", 27000))
        cliente.agregar_factura(factura)
        self.assertEqual(cliente.facturas[0].valor_total, 27000)

    def test_cliente_sin_cedula(self):
        with self.assertRaises(ValueError):
            Cliente("Sara Lopez", "")

    def test_cliente_sin_nombre(self):
        with self.assertRaises(ValueError):
            Cliente("", "1088123456")


if __name__ == "__main__":
    unittest.main()
