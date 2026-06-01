"""
Dada una lista con elementos repetidos (ej: [1, 2, 2, 3, 4, 4, 4, 5, 1, 6]), crea una nueva
lista que contenga los mismos elementos pero sin ninguna repetición.

Restricción: Prohibido convertir la lista en un conjunto usando set(), y
prohibido usar el operador in para verificar si ya agregaste el elemento a la
nueva lista. Debes usar un bucle anidado o un control estricto de punteros
para comprobar duplicados.
"""

lista = [1, 2, 2, 3, 4, 4, 4, 5, 1, 6]

nueva = []

for num in lista:
    if not nueva:
        nueva.append(num)
    else:
        es_duplicado = False
        for i in range(len(nueva)):
            if num == nueva[i]:
                es_duplicado = True
                break

        if not es_duplicado:
            nueva.append(num)
            

print(nueva)

# SOLUCION CON FOR ELSE
"""
lista = [1, 2, 2, 3, 4, 4, 4, 5, 1, 6]
nueva = []

for num in lista:
    if not nueva:
        nueva.append(num)
    else:
        for i in range(len(nueva)):
            if num == nueva[i]:
                break  # Si encuentra un duplicado, rompe el "for" y NO entra al "else"
        else:
            # Este else le pertenece al FOR interno, no al IF.
            # Solo se ejecuta si el bucle terminó sin activar ningún break (o sea, no es duplicado).
            nueva.append(num)

print(nueva)
"""
