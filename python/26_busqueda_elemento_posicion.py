"""
Dada una lista de números ya definidos en el código y un número introducido por
el usuario, determina si el número existe en la lista. Si existe, muestra en qué
índice se encuentra por primera vez. Si no, muestra un mensaje de error.

Restricción: Prohibido usar el operador in sobre la lista (ej. if num in lista) y
prohibido usar .index(). Recorre la lista elemento por elemento comparando
manualmente.
"""

lista = [10,23,44,1,2,6,90,100,22,33,4,61,15,7,8]

print("Lista de numeros: [ ",end="")
for num in lista:
    print(f"{num}",end=" ")
print("]")


numero = int(input("\nIngresa un numero: "))

indice_aparicion = None
for i in range(len(lista)):
    if numero == lista[i]:
        indice_aparicion = i
        break


if indice_aparicion is not None:
    print(f"El numero ingresado aparece en el indice {indice_aparicion} de la lista")
else:
    print(f"Error, el numero no aparece en la lista.")
