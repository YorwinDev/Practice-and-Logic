"""
Pide una cadena de texto e indica si contiene al menos una letra mayúscula.
El programa debe detener la búsqueda y responder "Sí" en cuanto encuentre
la primera.

Restricción: No uses .isupper() sobre toda la cadena. Compara cada carácter
usando rangos de texto o códigos ASCII (si sabes usarlos), o validando letra
por letra de forma manual.
"""

cadena = input("Ingrese texto: ")

for letra in cadena:
    if letra in "ABCDEFGHIJKLMNÑOPQRSTUVWXYZÁÉÍÓÚ":
        print("Sí")
        break

# SOLUCIÓN IA
"""
PYTHONIC
if 'A' <= letra <= 'Z' or letra in "ÁÉÍÓÚÑ":
    print("Sí")
    break

CODIGOS ASCII
if 65 <= ord(letra) <= 90:
    print("Sí")
    break
"""
