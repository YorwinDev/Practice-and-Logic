"""
Desarrolle un programa que pida una cadena de caracteres y muestre en pantalla
el numero de caracteres sin usar funciones.
"""

cadena = input("Ingrese texto: ")

contador = 0
for caracter in cadena:
    contador += 1

print(f"La cadena ingresada tiene: {contador} caracteres")
