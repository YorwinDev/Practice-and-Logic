"""
Pide una palabra al usuario (por ejemplo, "radar" o "reconocer") y determina
si es un palíndromo (se lee igual de izquierda a derecha que de derecha a
izquierda).

Restricción: No puedes usar el slicing [::-1] para invertir la palabra de
golpe. Compara los caracteres extremos usando índices.
"""

palabra = input("Ingresa una palabra: ").lower()

invertida = ""
for l in palabra:
    invertida = l + invertida

if invertida == palabra:
    print("La palabra ingresada es un palindromo.")
else:
    print("No es palindromo.")

""" SOLUCION IA

palabra = input("Ingresa una palabra: ").lower()

# Eliminamos espacios por si el usuario introduce una frase (opcional pero recomendado)
palabra = palabra.replace(" ", "")

es_palindromo = True
inicio = 0
fin = len(palabra) - 1

# El bucle corre mientras los índices no se crucen en el centro
while inicio < fin:
    if palabra[inicio] != palabra[fin]:
        es_palindromo = False
        break  # Si un extremo no coincide, ya no es palíndromo y salimos
    
    # Movemos los índices hacia el centro
    inicio += 1
    fin -= 1

if es_palindromo:
    print("La palabra ingresada es un palíndromo.")
else:
    print("No es palíndromo.")

    """
