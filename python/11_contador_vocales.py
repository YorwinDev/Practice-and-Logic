"""
Pide una cadena de texto al usuario y cuenta cuántas vocales (a, e, i, o, u)
contiene en total. No importa si están en mayúsculas o minúsculas.

Restricción: Prohibido usar .count() o el operador in contra la cadena completa.
Recorre la cadena carácter por carácter.

Mi solucion

cadena = input("Ingrese texto: ").lower()

contador_vocales = 0
for letra in cadena:
    if letra == 'a' or letra == 'e' or letra == 'i' or letra == 'o' or letra == 'u':
        contador_vocales += 1


print(f"La cadena ingresada tiene {contador_vocales} vocales.")
        """

cadena = input("Ingrese texto: ").lower()

contador_vocales = 0
vocales = "aeiou"  

for letra in cadena:
       if letra in vocales:
        contador_vocales += 1

print(f"La cadena ingresada tiene {contador_vocales} vocales.")
