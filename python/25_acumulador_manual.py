"""
Pide al usuario cuántos números desea ingresar. Luego, solicita esos números
uno por uno y almacénalos en una lista. Al final, calcula y muestra la suma
de todos los elementos y su promedio.

Restricción: Prohibido usar sum() y len(). Debes contar los elementos y
sumarlos recorriendo la lista con un bucle.
"""

cantidad_numeros = int(input("Cuantos numeros desea ingresar: "))

if cantidad_numeros > 0:
    
    lista = []
    for i in range(cantidad_numeros):
        num = int(input("Digite el numero a ingresar: "))
        lista.append(num)


    contador = 0
    sumatoria = 0
    for elemento in lista:
        contador += 1
        sumatoria += elemento

    promedio = sumatoria / contador


    print(f"\nNumeros ingresados en la lista de {cantidad_numeros} elementos: {lista}")
    print(f"\nLa sumatoria de todos los elementos es: {sumatoria}")
    print(f"\nEl promedio de todos ellos es: {promedio}")
else:
    print("Debe digitar un numero positivo mayor que 0.")
