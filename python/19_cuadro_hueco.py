"""
Pide al usuario un número entero N. Dibuja en la pantalla un cuadrado de
lado N usando asteriscos (*), pero el cuadrado debe estar hueco por dentro
(solo se pintan los bordes).

Restricción: Controla cuándo imprimir un asterisco y cuándo un espacio en
blanco basándote en la posición de las filas y columnas del bucle.
"""
num = int(input("Digite un numero: "))

for i in range(num):
    for j in range(num):
        # Condición: Si es la primera/última fila, O la primera/última columna
        if i == 0 or i == num - 1 or j == 0 or j == num - 1:
            print("*", end=" ")
        else:
            print(" ", end=" ")
    
    # Cuando termina una fila, hacemos un salto de línea vacío
    print()
