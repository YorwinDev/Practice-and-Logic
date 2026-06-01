"""
Pide una cadena de texto al usuario y genera una nueva cadena que elimine
todos los espacios en blanco que contenga.

Restricción: Prohibido usar .replace(" ", "") o métodos similares.
Filtra los espacios de forma manual en un bucle.
"""

cadena = input("Ingrese texto: ")

nueva = ""

for c in cadena:
    if c != " ":
        nueva += c

print(f"\nEl texto sin espacios en blanco: {nueva}")
