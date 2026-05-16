# ALGORITMO: NÚMERO MENOR

# Encabezado
print("===================================")
print(" IDENTIFICAR EL NÚMERO MENOR ")
print("===================================\n")

# Solicita el primer número
menor = float(input("Ingrese el número 1: "))

# Solicita los demás números
for i in range(2, 11):

    # Entrada de datos
    numero = float(input(f"Ingrese el número {i}: "))

    # Verifica si es menor
    if numero < menor:

        # Actualiza el valor
        menor = numero

# Resultado
print("\nEl número menor ingresado es:", menor)

# Finalización
print("Proceso completado.")