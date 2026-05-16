# ALGORITMO: CONTAR NÚMEROS POSITIVOS

# Variable contador
contador_positivos = 0

# Encabezado
print("===================================")
print(" CONTADOR DE NÚMEROS POSITIVOS ")
print("===================================\n")

# Ciclo repetitivo
for i in range(1, 6):

    # Solicita número
    numero = float(input(f"Ingrese el número {i}: "))

    # Valida si el número es positivo
    if numero > 0:

        # Incrementa contador
        contador_positivos += 1

# Resultado final
print("\nCantidad de números positivos:", contador_positivos)

# Fin
print("Validación finalizada.")