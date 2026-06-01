"""
Crea dos matrices de tamaño 2x2 con números definidos por ti. Desarrolla
la lógica para sumar ambas matrices posición por posición (la posición [0][0]
con la [0][0], la [0][1] con la [0][1], etc.) y guarda el resultado en una tercera
matriz.

Restricción: Debes construir la matriz de resultado vacía e ir insertando las filas
fila por fila tras calcular las sumas de las columnas con ciclos anidados.
"""

matriz_a = [
    [1, 2],
    [3, 4]
    ]
matriz_b = [
    [5, 6],
    [7, 8]
    ]

matriz_c = []

for f in range(len(matriz_a)):
    fila = []
    for c in range(len(matriz_a[f])):
        fila.append(matriz_a[f][c] + matriz_b[f][c])
    matriz_c.append(fila)

print("La suma de ambas matrices es la matriz:\n")
for fil in matriz_c:
    for col in fil:
        print(col, end=" ")
    print()
