"""
Dadas dos listas numéricas diferentes introducidas en el código (ej: L1 = [1, 2, 3, 4] y
L2 = [3, 4, 5, 6]), crea una tercera lista que represente la unión de ambas, es decir,
que tenga todos los elementos de ambas listas pero sin repetir ninguno.

Restricción: Prohibido el uso de operaciones de conjuntos (|, union()) o el
operador in.
"""

L1 = [1, 2, 3, 4]
L2 = [3, 4, 5, 6]

L3 = []

for num in L1:
    L3.append(num)


for num in L2:
    repetido = False
    for i in range(len(L3)):
        if num == L3[i]:
            repetido = True
            break
    if not repetido:
        L3.append(num)

print(f"Lista con los elementos de ambas listas unidas: {L3}")
