"""
Pide al usuario 5 números y guárdalos en una lista. Ordena la lista de menor a
mayor utilizando el algoritmo de ordenamiento burbuja y muéstrala ordenada.

Restricción: Prohibido usar .sort() o sorted(). Debes intercambiar la posición
de los elementos manualmente usando bucles anidados y una variable
temporal para los intercambios.
"""

lista = []
print("\tIngrese 5 numeros para llenar la lista\n")
for i in range(5):
    elemento = int(input("Digite un numero para ingresar a la lista: "))
    lista.append(elemento)

print(f"\nLista original: {lista}")

#Ordenamiento
for i in range(len(lista)):
    for j in range(len(lista) - 1 - i):
        if lista[j] > lista[j + 1]:
            # lista[j], lista[j + 1] = lista[j + 1], lista[j]
            # Variable temporal
            temporal = lista[j]
            lista[j] = lista[j + 1]
            lista[j + 1] = temporal

print(f"Lista ordenada de menor a mayor: {lista}")
