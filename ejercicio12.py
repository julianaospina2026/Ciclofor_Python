# ALGORITMO: NÚMERO MAYOR

# Encabezado
print("===================================")
print(" IDENTIFICAR EL NÚMERO MAYOR ")
print("===================================\n")

# Solicita primer número
mayor = float(input("Ingrese el número 1: "))

# Solicita los demás números
for i in range(2, 11):

    # Entrada de datos
    numero = float(input(f"Ingrese el número {i}: "))

    # Verifica si el número actual es mayor
    if numero > mayor:

        # Actualiza variable
        mayor = numero

# Resultado final
print("\nEl número mayor ingresado es:", mayor)

# Fin
print("Proceso terminado.")