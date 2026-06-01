"""
Dada una matriz de dimensiones 3x4 (3 filas y 4 columnas) con números
enteros, calcula la suma de los elementos de cada fila de forma individual y
muestra el resultado de cada una.

Restricción: Prohibido usar sum(). Debes recorrer las columnas de cada fila y
acumular el valor manualmente en una variable que se reinicie al cambiar
de fila.
"""

matriz= [[2,4,6,8],[3,6,9,12],[4,8,12,16]]

suma_por_fila = []

for fila in matriz:
    sumatoria = 0
    for column in fila:
        sumatoria += column
    suma_por_fila.append(sumatoria)


print("La suma de los elementos de cada fila:\n")
for i in range(len(suma_por_fila)):
    print(f"Fila {i + 1}: {suma_por_fila[i]}")
    

# Impresion por enumerate
'''
print("La suma de los elementos de cada fila:\n")
for i, suma in enumerate(suma_por_fila, start=1):
    print(f"Fila {i}: {suma}")
'''
