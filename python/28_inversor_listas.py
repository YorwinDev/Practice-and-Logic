"""
Dada una lista con 6 elementos de cualquier tipo (ej: [10, "Python", 3.14, True, "Hola",
99]), modifica la lista o crea una nueva que contenga los mismos elementos pero
en el orden exactamente inverso.

Restricción: Prohibido usar .reverse() o el truco de slicing [::-1]. Debes
resolverlo recorriendo la lista desde el último índice hacia el primero con un
bucle decreciente.
"""

lista = []
for i in range(6):
    elemento = input(f"Ingresa un elemento a la lista ({i + 1}/6): ")
    lista.append(elemento)

lista_inversa = []
i = 5
while i >= 0:
    lista_inversa.append(lista[i])
    i -= 1

print(f"\nLa lista ingresada originalmente: {lista}")
print(f"La lista en orden inverso: {lista_inversa}")
