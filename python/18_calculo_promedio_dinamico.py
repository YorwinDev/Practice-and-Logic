"""
Crea un programa que pida números continuamente al usuario hasta que este
introduzca un número negativo. En ese momento, el programa se detiene y
muestra el promedio de todos los números positivos ingresados.


Restricción: No guardes los números en listas. Debes llevar un contador de
entradas y un acumulador de la suma en variables simples.
"""

print("Ingrese numeros para calcular el promedio.\nDigite un numero negativo si desea calcular.\n\n")
sumatoria = 0
contador = 0
while True:
    numero = int(input("Digite un numero: "))
    if numero >= 0:
        contador += 1
        sumatoria += numero
    else:
        if contador > 0:
            promedio = sumatoria / contador
            print(f"El promedio es: {promedio}")
        else:
            print("No se ingresaron números positivos para calcular el promedio.")
        break
