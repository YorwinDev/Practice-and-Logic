"""
Desarrolla un programa que reciba una lista de números y los ordene de manera
ascendente sin usar funciones.
"""

lista = []

# Llenamos la lista
while True:
    elemento = int(input("ingrese un numero para agregar a la lista: "))
    lista += [elemento]
    opcion = input("\nDesea agregar otro numero? (s/n)")

    if opcion == 's' or opcion == 'S':
        continue
    else:
        break

# Ordenamos
for i in range(len(lista)):
    for j in range(len(lista) - 1 - i):
        if lista[j] > lista[j + 1]:
            lista[j], lista[j + 1] = lista[j + 1], lista[j]

print("\n\nLista de numeros ordenada: ", lista)
