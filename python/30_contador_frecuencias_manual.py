"""
Pide al usuario una cadena de texto. Construye un diccionario donde las claves
sean los caracteres de la cadena y los valores sean la cantidad de veces que se
repite cada carácter.

Restricción: Prohibido usar .count() o la librería collections.Counter. Debes
verificar manualmente si el carácter ya existe en las llaves del diccionario
para sumarle 1, o inicializarlo en 1 si es nuevo.
"""

cadena = input("Ingresa texto: ")

diccionario = {}
for letra in cadena:
    if letra not in diccionario:
        diccionario[letra] = 1
    else:
        diccionario[letra] += 1

print(f"Diccionario: {diccionario}")

# Solucion IA
"""
cadena = input("Ingresa texto: ")
diccionario = {}

for letra in cadena:
    # Si 'letra' no existe, .get() devuelve 0 y le suma 1.
    # Si ya existe, devuelve su valor actual y le suma 1.
    diccionario[letra] = diccionario.get(letra, 0) + 1

print(f"Diccionario: {diccionario}")
"""
