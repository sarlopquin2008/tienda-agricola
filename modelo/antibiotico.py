class Antibiotico:
    """Medicina para animales de granja."""

    TIPOS_ANIMAL = ["Bovinos", "Caprinos", "Porcinos"]

    def __init__(self, nombre, dosis, tipo_animal, precio):
        if not nombre:
            raise ValueError("El nombre del antibiótico es obligatorio")
        if dosis is None or dosis < 400 or dosis > 600:
            raise ValueError("La dosis debe estar entre 400Kg y 600Kg")
        if tipo_animal not in Antibiotico.TIPOS_ANIMAL:
            raise ValueError("El tipo de animal debe ser Bovinos, Caprinos o Porcinos")
        if precio is None or precio <= 0:
            raise ValueError("El precio debe ser mayor a 0")

        self.nombre = nombre
        self.dosis = dosis
        self.tipo_animal = tipo_animal
        self.precio = precio

    def obtener_precio(self):
        return self.precio
