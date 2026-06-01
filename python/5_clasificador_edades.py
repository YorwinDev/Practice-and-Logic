"""
Desarrolle un programa que pida al usuario su edad e indique a que grupo
pertenece:
- 1 a 11 años niñez
- 12 a 15 años preadolescencia
- 16 a 18 años adolescencia
- 19 a 27 años joven adultez
- 28 a 42 años adultez
- 43 a 53 vejez
- mas de 54 tercera edad
"""

edad = int(input("Digite su edad: "))
salida = "S/G"

if edad >= 1 and edad <= 11:
    salida = 'niñez'
elif edad >= 12 and edad <= 15:
    salida = 'preadolescencia'
elif edad >= 16 and edad <= 18:
    salida = 'adolescencia'
elif edad >= 19 and edad <= 27:
    salida = 'joven adultez'
elif edad >= 28 and edad <= 42:
    salida = 'adultez'
elif edad >= 43 and edad <= 53:
    salida = 'vejez'
elif edad >= 54:
    salida = 'tercera edad'

print("\n\nPertenece al grupo de: ", salida)
    
