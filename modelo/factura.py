class Factura:
    """Una factura (o pedido) está compuesta por los productos comprados."""

    def __init__(self, fecha):
        if not fecha:
            raise ValueError("La fecha de la factura es obligatoria")

        self.fecha = fecha
        self.productos = []      # aquí se guardan los productos del pedido
        self.valor_total = 0

    def agregar_producto(self, producto):
        if producto is None:
            raise ValueError("No se puede agregar un producto vacío")
        self.productos.append(producto)
        self.calcular_total()

    def calcular_total(self):
        total = 0
        for producto in self.productos:
            total = total + producto.obtener_precio()
        self.valor_total = total
        return self.valor_total
