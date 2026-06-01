"""
Pide un número entero positivo N. Muestra en pantalla todos los números pares
que existen desde N bajando hasta el 0.

Restricción: Obligatorio utilizar un bucle while decreciente (restando en
cada iteración) y una validación de números pares.
"""

numero = int(input("Digite un numero entero positivo: "))

print(f"\nNumeros pares desde {numero}:\n")
while numero >= 0:
    if numero % 2 == 0:
        print(numero, end=" ")
    numero -= 1

# SOLUCION IA
"""
numero = int(input("Digite un numero entero positivo: "))

# Ajuste inicial: Si el número es impar, lo bajamos al par más cercano antes de entrar al bucle
if numero % 2 != 0:
    numero -= 1

print(f"\nNumeros pares desde {numero}:\n")
while numero >= 0:
    print(numero, end=" ")
    numero -= 2  # ¡Restamos de 2 en 2!
"""
