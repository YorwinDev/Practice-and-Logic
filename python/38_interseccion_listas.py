"""
Utilizando las mismas dos listas del ejercicio anterior, genera una nueva lista que
contenga únicamente los elementos que están presentes en ambas listas al mismo
tiempo (en el ejemplo anterior, el resultado debería ser [3, 4]).

Restricción: Resuélvelo mediante bucles anidados (for dentro de un for) para
comparar cada elemento de la primera lista contra todos los de la segunda.
"""

L1 = [1,2,3,4]
L2 = [3,4,5,6]

L3 = []

for n1 in L1:
    for n2 in L2:
        if n1 == n2:
            L3.append(n1)
            break


print(f"La interseccion de las listas es: {L3}")
