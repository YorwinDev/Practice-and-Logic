"""
Dadas dos palabras introducidas por el usuario, crea una sola cadena que
contenga la primera palabra en su orden normal y la segunda pegada
inmediatamente después pero al revés.

Restricción: Aplica lo aprendido en tus retos anteriores de forma combinada sin
usar funciones de ayuda.
"""

def voltear(cadena):
    nueva = ""
    for letra in cadena:
        nueva = letra + nueva

    return nueva

palabra1 = input("Ingresa una palabra: ")
palabra2 = input("Ingresa otra palabra: ")

concatenacion = palabra1 + voltear(palabra2)
print(f"\nLa concatenacion de ambas es: {concatenacion}")
