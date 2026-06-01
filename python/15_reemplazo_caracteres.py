"""
Pide una cadena de texto, una letra objetivo y una letra de reemplazo.
Construye y muestra una nueva cadena donde cada aparición de la
letra objetivo cambie por la de reemplazo.

Restricción: Prohibido usar .replace(" ", "") o métodos similares.
Filtra los espacios de forma manual en un bucle.
"""

cadena = input("Ingresa texto: ")
letra_objetivo = input("Ingresa una letra objetivo: ").lower()
letra_replace = input("Ingresa una letra de reemplazo: ").lower()

nueva = ""
for i in range(len(cadena)):
    if cadena[i] == letra_objetivo:
        nueva += letra_replace
    else:
        nueva += cadena[i]


print(f"La nueva cadena es: {nueva}")
