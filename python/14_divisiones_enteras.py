"""
Pide al usuario dos números: un dividendo y un divisor.
Calcula el cociente entero y el residuo de la división
sin utilizar los operadores /, // o %.

Restricción: Utiliza un bucle while para restar sucesivamente el
divisor al dividendo hasta que ya no se pueda más.
"""

dividendo = int(input("Digite el numero dividendo: "))
divisor = int(input("Digite el numero divisor: "))

residuo = dividendo 
cociente = 0

if divisor == 0:
    print("\nError: No se puede dividir entre cero.")
else:
    while residuo >= divisor:
        residuo -= divisor
        cociente += 1

    print(f"\nEl cociente de la division: {cociente}")
    print(f"El residuo de la division: {residuo}")
