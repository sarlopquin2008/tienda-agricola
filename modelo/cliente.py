class Cliente:
    """Cliente habitual de la tienda, con su historial de facturas."""

    def __init__(self, nombre, cedula):
        if not nombre:
            raise ValueError("El nombre del cliente es obligatorio")
        if not cedula:
            raise ValueError("La cédula del cliente es obligatoria")

        self.nombre = nombre
        self.cedula = cedula
        self.facturas = []   # historial de compras (un cliente tiene muchas facturas)

    def agregar_factura(self, factura):
        if factura is None:
            raise ValueError("No se puede agregar una factura vacía")
        self.facturas.append(factura)
