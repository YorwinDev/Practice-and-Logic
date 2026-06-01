"""
Dada una lista de números desordenados, encuentra cuál es el número más
grande y cuál es el número más pequeño. Muestra ambos en pantalla al finalizar.

Restricción: Estrictamente prohibido usar max(), min() o aplicar un
ordenamiento previo. Debes recorrer la lista una sola vez estableciendo dos
variables de control y comparando elemento por elemento.
"""

lista = [12,14,56,7,8,9,21,33,42,67,89,2,4,99,54,3,1,0,-3,-55,-5]

mayor = lista[0]
menor = lista[0]
for num in lista:
    if num > mayor:
        mayor = num
    if num < menor:
        menor = num

print(f"Numero mas grande: {mayor}")
print(f"Numero mas pequeño: {menor}")
