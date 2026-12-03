from modelo.producto_control import ProductoControl


class ControlPlagas(ProductoControl):
    """Un control de plagas ES UN producto de control (herencia)."""

    def __init__(self, registro_ica, nombre, frecuencia_aplicacion, valor, periodo_carencia):
        # Llamamos al constructor de la clase padre
        super().__init__(registro_ica, nombre, frecuencia_aplicacion, valor)

        if periodo_carencia is None or periodo_carencia < 0:
            raise ValueError("El periodo de carencia es obligatorio y no puede ser negativo")

        self.periodo_carencia = periodo_carencia  # días entre la última aplicación y la cosecha
