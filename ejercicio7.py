# ALGORITMO: SUMA DE 5 NÚMEROS

# Inicializa acumulador
suma = 0

# Mensaje inicial
print("===================================")
print(" SUMA DE 5 NÚMEROS ")
print("===================================\n")

# Ciclo repetitivo
for i in range(1, 6):

    # Solicita el número
    numero = float(input(f"Ingrese el número {i}: "))

    # Acumula el valor
    suma += numero

# Resultado final
print("\nLa suma total es:", suma)

# Finalización
print("Programa finalizado correctamente.")