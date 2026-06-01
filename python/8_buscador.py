"""
Desarrolle un programa que pida al usuario una cadena de texto y
luego una sola letra. El programa debe mostrar en pantalla cuántas
veces aparece esa letra en la cadena.

Restricción: No puedes usar el operador in para buscar,
ni métodos como .count() o .find().
"""

cadena = input("Ingrese texto: ")
letra = input("ingrese una letra: ")

contador = 0
for l in cadena:
    if l == letra:
        contador += 1

print(f"La letra '{letra}' aparece {contador} veces en la cadena de texto")
