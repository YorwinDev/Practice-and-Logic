"""
Pide al usuario dos números enteros positivos (A y B).
Calcula y muestra el resultado de multiplicar A por B, pero sin utilizar el
operador de multiplicación (*).

Restricción: Resuélvelo sumando el número A tantas veces como
indique el número B utilizando un bucle.
"""

numA = int(input("Ingrese un numero entero positivo: "))
numB = int(input("Ingrese otro numero entero positivo: "))

if numA <= 0 or numB <= 0:
    print("\nDebe ingresar solo numeros enteros positivos.")
else:
    if numB > numA:
    numA, numB = numB, numA
    
    resultado = 0
    for i in range(numB):
        resultado += numA

    print(f"\nEl resultado de la multiplicación es: {resultado}")
