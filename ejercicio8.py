# ALGORITMO: PROMEDIO DE 5 NÚMEROS

# Inicializa acumulador
suma = 0

# Encabezado
print("===================================")
print(" PROMEDIO DE 5 NÚMEROS ")
print("===================================\n")

# Solicita 5 números
for i in range(1, 6):

    # Entrada de datos
    numero = float(input(f"Ingrese el número {i}: "))

    # Acumula los números
    suma += numero

# Calcula el promedio
promedio = suma / 5

# Muestra resultado
print("\nEl promedio calculado es:", promedio)

# Fin del programa
print("Proceso ejecutado exitosamente.")