"""
Pide una cadena de texto al usuario y determina si el texto está compuesto
únicamente por números (dígitos del 0 al 9), mostrando un mensaje
informativo al final.

Restricción: Prohibido usar métodos como .isdigit(), .isnumeric() o
conversiones directas dentro de un try-except ValueError.
Compara carácter por carácter.
"""

cadena = input("Ingrese texto: ")

if len(cadena) == 0:
    SoloNumeros = False
else:
    SoloNumeros = True
    for caracter in cadena:
        if caracter not in "1234567890":
            SoloNumeros = False
            break


if SoloNumeros:
    print("\nLa cadena de texto esta compuesta unicamente por numeros.")
else:
    print("\nCadena de texto normal o vacia")
