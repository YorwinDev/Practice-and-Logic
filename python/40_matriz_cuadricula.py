"""
Dada una matriz de $3 \times 3$ representada como una lista de listas:
matriz = [
[1, 2, 3],
[4, 5, 6],
[7, 8, 9]
]

Muestra la matriz en la pantalla simulando una cuadrícula real, donde cada fila
ocupe una línea física de texto.

Restricción: No hagas print(matriz). Usa bucles anidados (filas y columnas)
para imprimir los números uno al lado del otro separados por un espacio.
"""

matriz = [[1, 2, 3],[4, 5, 6],[7, 8, 9]]

print("Matriz:\n")
for fila in matriz:
    for columna in fila:
        print(columna, end=" ")
    print()
