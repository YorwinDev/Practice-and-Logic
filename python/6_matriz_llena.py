"""
Desarrolle un programa que llene e imprima una matriz de numeros
"""

filas = int(input("Ingrese el numero de filas: "))
columnas = int(input("Ingrese el numero de columnas: "))

# Logica del llenado
matriz = []
for i in range(filas):
    fila = []
    for j in range(columnas):
        elemento = int(input(f"\nIngrese el elemento [{i + 1},{j + 1}]: "))
        fila += [elemento]
    matriz += [fila]

# Mostrarla
print("\n\nMatriz ingresada:\n")
for celda in matriz:
    print(celda)
