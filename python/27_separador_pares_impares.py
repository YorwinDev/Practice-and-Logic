"""
Crea un programa que solicite 8 números enteros al usuario y los guarde en una
lista. Luego, sin crear funciones, distribuye estos números en dos listas nuevas:
una para los números pares y otra para los impares. Muestra ambas listas al final.

Restricción: No utilices métodos avanzados. Recorre la lista original utilizando
el operador de módulo (% 2) para decidir a qué lista vacía añadir el
elemento mediante .append().
"""

print("\t----- Ingresa 8 numeros -----\t\n")

lista_original = []
for i in range(8):
    num = int(input("Digite un numero entero para ingresar a la lista: "))
    lista_original.append(num)

pares = []
impares = []

for n in lista_original:
    if n % 2 == 0:
        pares.append(n)
    else:
        impares.append(n)

print(f"\nLista de numeros original: {lista_original}")
print(f"Lista de numeros pares: {pares}")
print(f"Lista de numeros impares: {impares}")
