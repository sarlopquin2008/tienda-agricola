# Tienda Agrícola - Herencia y Relaciones (POO)

Sistema de facturación para una tienda agrícola en Python.

**Integrante:** Sara Lopez Quintero
**Docente:** Alejandro Rodas Vásquez - Universidad Tecnológica de Pereira

## Estructura

```
tienda_agricola/
├── modelo/                    # Componente Modelo (una clase por archivo)
│   ├── producto_control.py    # Clase padre
│   ├── control_plagas.py      # Hereda de ProductoControl
│   ├── control_fertilizantes.py
│   ├── antibiotico.py
│   ├── factura.py
│   └── cliente.py
├── tests/                     # Componente Test (pruebas unitarias)
│   ├── test_productos.py
│   ├── test_factura.py
│   └── test_cliente.py
└── main.py                    # Programa de ejemplo para hacer debug
```

## Cómo correr las pruebas

```
python -m unittest discover -s tests -t . -v
```

## Cómo correr el programa

```
python main.py
```
