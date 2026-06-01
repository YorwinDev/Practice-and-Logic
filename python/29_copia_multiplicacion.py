"""
Dada una lista numérica de 5 elementos, genera una nueva lista donde cada
elemento sea el doble del elemento correspondiente en la lista original. Muestra
ambas listas.

Restricción: Prohibido usar comprensión de listas ([x*2 for x in lista]). Hazlo de
la forma tradicional inicializando una lista vacía y usando un bucle para
insertar los resultados.
"""

lista = []
for i in range(5):
    num = int(input(f"Ingrese un numero para la lista ({i + 1}/5): "))
    lista.append(num)

multiplicada = []
for num in lista:
    multiplicada.append(num*2)


print(f"\nLista original: {lista}")
print(f"Lista con el doble de cada elemento: {multiplicada}")
