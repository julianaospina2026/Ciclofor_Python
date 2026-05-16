# ALGORITMO: MÚLTIPLOS DE 3

# Encabezado
print("===================================")
print(" MÚLTIPLOS DE 3 DEL 1 AL 50 ")
print("===================================\n")

# Recorre números del 1 al 50
for numero in range(1, 51):

    # Verifica múltiplos de 3
    if numero % 3 == 0:

        # Muestra el múltiplo
        print("Múltiplo de 3:", numero)

# Finalización
print("\nProceso completado.")