"""
Desarrolle un programa que pida una cadena de caracteres y muestre en
pantalla la misma cadena pero invertida (al revés).

Restricción: No puedes usar el truco de "slicing" cadena[::-1], ni la
función reversed(), ni listas auxiliares con .reverse().
Tienes que construir la nueva cadena carácter por carácter.
"""

cadena = input("Ingrese texto: ")

invertida = ""

for l in cadena:
    invertida = l + invertida

print(f"El texto invertido es: {invertida}")
