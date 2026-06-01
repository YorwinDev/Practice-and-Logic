"""
Pide al usuario 5 números enteros uno por uno. Al finalizar,
muestra en pantalla cuál fue el número más grande introducido.

Restricción: Prohibido usar la función max() o almacenar los
números en una lista para ordenarla. Debe resolverse evaluando
en tiempo real con condicionales.
"""

mayor = int(input(f"Digite un numero: "))

for i in range(4):
    numero = int(input(f"Digite un numero: "))

    if numero > mayor:
        mayor = numero

print(f"El numero mas grande introducido fue: {mayor}")
