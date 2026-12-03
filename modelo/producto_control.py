class ProductoControl:
    """Clase padre de los productos de control (plagas y fertilizantes)."""

    def __init__(self, registro_ica, nombre, frecuencia_aplicacion, valor):
        # Todos los atributos son obligatorios
        if not registro_ica:
            raise ValueError("El registro ICA es obligatorio")
        if not nombre:
            raise ValueError("El nombre del producto es obligatorio")
        if frecuencia_aplicacion is None or frecuencia_aplicacion <= 0:
            raise ValueError("La frecuencia de aplicación debe ser mayor a 0 días")
        if valor is None or valor <= 0:
            raise ValueError("El valor del producto debe ser mayor a 0")

        self.registro_ica = registro_ica
        self.nombre = nombre
        self.frecuencia_aplicacion = frecuencia_aplicacion  # cada cuántos días se aplica
        self.valor = valor

    def obtener_precio(self):
        return self.valor
