"""
Escribe un programa que solicite al usuario un número entero positivo n.
Utilizando este número, el programa debe dibujar en la pantalla un
triángulo completo (equilátero/isósceles) de altura n, asegurándote
de que no quede recostado hacia la izquierda, sino perfectamente centrado.
"""

n = int(input("Digite un numero: "))
car = input("Ingrese un caracter: ")
car = car[0]

for i in range(1, n + 1):
    for j in range(n - i):
        print(" ", end="")
    print(car * (i * 2 - 1))
