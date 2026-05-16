# ALGORITMO: TABLA DE MULTIPLICAR

# El programa genera la tabla de multiplicar
# de un número ingresado por el usuario.

# Título
print("===================================")
print(" TABLA DE MULTIPLICAR ")
print("===================================\n")

# Solicita el número al usuario
numero = int(input("Ingrese un número entero: "))

# Mensaje informativo
print(f"\nTabla de multiplicar del número {numero}\n")

# Ciclo repetitivo desde 1 hasta 10
for i in range(1, 11):

    # Realiza la multiplicación
    resultado = numero * i

    # Muestra la operación completa
    print(f"{numero} x {i} = {resultado}")

# Mensaje final
print("\nTabla generada exitosamente.")