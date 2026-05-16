# ALGORITMO: CONTAR NÚMEROS PARES

# Inicializa contador
contador_pares = 0

# Encabezado
print("===================================")
print(" CONTADOR DE NÚMEROS PARES ")
print("===================================\n")

# Solicita 5 números
for i in range(1, 6):

    # Entrada del número
    numero = int(input(f"Ingrese el número {i}: "))

    # Verifica si el número es par
    if numero % 2 == 0:

        # Incrementa contador
        contador_pares += 1

# Resultado final
print("\nCantidad de números pares:", contador_pares)

# Fin del programa
print("Proceso terminado correctamente.")