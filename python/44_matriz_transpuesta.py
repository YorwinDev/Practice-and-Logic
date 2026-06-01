"""
Dada una matriz de 2x3 (2 filas, 3 columnas), genera su matriz transpuesta.
La transposición consiste en transformar las filas en columnas y las columnas en
filas, obteniendo una matriz resultante de 3x2.

Restricción: Resuélvelo mapeando manualmente las posiciones inversas
mediante bucles indexados en el orden correcto.
"""

matriz = [
    [1, 2, 3],
    [4, 5, 6]
    ]

transpuesta = []

for c in range(len(matriz[0])):
    fila = []
    for f in range(len(matriz)):
        fila.append(matriz[f][c])
    transpuesta.append(fila)


print(f"La matriz transpuesta es: \n")
for f in transpuesta:
    for c in f:
        print(c, end=" ")
    print()
