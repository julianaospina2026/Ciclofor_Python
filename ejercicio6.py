# ALGORITMO: SUMA DEL 1 AL 100

# Inicializa la variable acumuladora
suma_total = 0

# Encabezado
print("===================================")
print(" SUMA DE NÚMEROS DEL 1 AL 100 ")
print("===================================\n")

# Recorre los números del 1 al 100
for numero in range(1, 101):

    # Acumula el valor actual
    suma_total += numero

# Muestra el resultado final
print("La suma total es:", suma_total)

# Mensaje final
print("\nOperación completada correctamente.")