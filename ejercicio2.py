# ALGORITMO: NÚMEROS DESCENDENTES DEL 10 AL 1

# El programa muestra números en orden descendente
# utilizando un ciclo for con decremento.

# Título del programa
print("===================================")
print(" NÚMEROS DESCENDENTES ")
print("===================================\n")

# Ciclo descendente
# range(10, 0, -1)
# - Inicia en 10
# - Finaliza en 1
# - Decrementa de uno en uno
for numero in range(10, 0, -1):

    # Imprime el número actual
    print("Número:", numero)

# Mensaje final
print("\nConteo descendente finalizado.")