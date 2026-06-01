"""
Dado un diccionario donde las llaves son nombres de países y los valores son sus
capitales (ej: {"España": "Madrid", "Francia": "París", "Italia": "Roma"}), crea un nuevo
diccionario donde las capitales sean las llaves y los países sean los valores.

Restricción: No utilices funciones de librerías externas. Recorre el diccionario
base elemento por elemento asignando la relación invertida en el nuevo
diccionario.
"""

paises = {"España": "Madrid", "Francia": "París", "Italia": "Roma"}

capitales = {}

for pais, capital in paises.items():
    capitales[capital] = pais


print(f"El diccionario original (paises:capitales): {paises}")
print(f"El diccionario invertido (capitales:paises): {capitales}")

# SOLUCION CON COMPRENSION DE DICCIONARIOS
"""
paises = {"España": "Madrid", "Francia": "París", "Italia": "Roma"}

# Invertimos llave y valor en una sola línea
capitales = {capital: pais for pais, capital in paises.items()}

print(f"El diccionario invertido: {capitales}")
"""
