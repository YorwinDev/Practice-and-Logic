"""
Dada una matriz cuadrada de 4x4, extrae todos los números que se
encuentran en su diagonal principal (desde la esquina superior izquierda a la
inferior derecha) y guárdalos en una lista plana. Muestra la lista al final.

Restricción: Controla el acceso a los elementos asegurándote de que el
índice de la fila sea exactamente igual al índice de la columna en cada
paso.
"""

matriz = [
    [10,15,20,25],
    [30,35,40,45],
    [50,55,60,65],
    [70,75,80,85]
    ]

diagonal_p = []

for i in range(len(matriz)):
    diagonal_p.append(matriz[i][i])

print(f"La diagonal principal de la matriz es: {diagonal_p}")


