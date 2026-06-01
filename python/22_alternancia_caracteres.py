"""
Pide una cadena de texto y genera una nueva donde las letras con índice par
estén en mayúsculas y las de índice impar estén en minúsculas
(ej: "Python" -> "PyThOn" u otra combinación según el índice).

Restricción: Lleva el control manual del índice de la posición actual
usando un contador mientras recorres la cadena.
"""

cadena = input("Ingresa texto: ")

nueva = ""
for i in range(len(cadena)):
    if i % 2 == 0:
        nueva += cadena[i].upper()
    else:
        nueva += cadena[i].lower()


print(f"\nNueva cadena de texto: {nueva}")


# SOLUCION MANUAL IA
"""
cadena = input("Ingresa texto: ")

nueva = ""
i = 0  # <--- Contador manual inicializado

while i < len(cadena):
    if i % 2 == 0:
        nueva += cadena[i].upper()
    else:
        nueva += cadena[i].lower()
    i += 1  # <--- Control manual del incremento

print(f"\nNueva cadena de texto: {nueva}")
"""
