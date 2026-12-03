from modelo import Cliente, Factura, ControlPlagas, ControlFertilizantes, Antibiotico

# Productos de la tienda
plaga = ControlPlagas("ICA-1234", "Lorsban", 15, 45000, 21)
fertilizante = ControlFertilizantes("ICA-5678", "Triple 15", 30, 98000, "2026-11-20")
antibiotico = Antibiotico("Oxitetraciclina", 500, "Bovinos", 32000)
antibiotico2 = Antibiotico("Penicilina", 450, "Porcinos", 27000)

# Primera factura con 3 productos
factura1 = Factura("2026-11-15")
factura1.agregar_producto(plaga)
factura1.agregar_producto(fertilizante)
factura1.agregar_producto(antibiotico)

# Segunda factura con 2 productos
factura2 = Factura("2026-12-01")
factura2.agregar_producto(antibiotico2)
factura2.agregar_producto(plaga)

# El cliente tiene 2 facturas en su historial
cliente = Cliente("Sara Lopez", "1088123456")
cliente.agregar_factura(factura1)
cliente.agregar_factura(factura2)

print("Cliente:", cliente.nombre, "- Cédula:", cliente.cedula)
for factura in cliente.facturas:
    print("Factura del", factura.fecha, "->", len(factura.productos), "productos, total $", factura.valor_total)
