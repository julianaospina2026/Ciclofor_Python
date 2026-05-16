# ALGORITMO: SISTEMA DE NOTAS

# Inicializa acumulador
suma_notas = 0

# Encabezado
print("===================================")
print(" SISTEMA DE NOTAS ")
print("===================================\n")

# Solicita 5 notas
for i in range(1, 6):

    # Entrada de nota
    nota = float(input(f"Ingrese la nota {i}: "))

    # Acumula nota
    suma_notas += nota

# Calcula promedio
promedio = suma_notas / 5

# Muestra promedio
print("\nPromedio final:", promedio)

# Verifica aprobación
if promedio >= 3.0:

    print("Estado del estudiante: APROBADO")

else:

    print("Estado del estudiante: REPROBADO")

# Finalización
print("\nEvaluación finalizada.")