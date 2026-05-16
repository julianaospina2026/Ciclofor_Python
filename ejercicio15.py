# ALGORITMO: CARRITO DE COMPRAS

# Variable acumuladora
total_compra = 0

# Encabezado
print("===================================")
print(" SISTEMA DE CARRITO DE COMPRAS ")
print("===================================\n")

# Solicita precios de productos
for i in range(1, 6):

    # Entrada del precio
    precio = float(input(f"Ingrese el precio del producto {i}: "))

    # Acumula el total
    total_compra += precio

# Muestra total
print("\nEl valor total de la compra es:", total_compra)

# Mensaje final
print("Gracias por utilizar el sistema.")