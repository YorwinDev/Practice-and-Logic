"""
Diseña un programa que permita al usuario registrar 3 contactos en un diccionario,
donde la llave sea el nombre y el valor sea el número de teléfono. Al final, el
programa debe imprimir la lista de contactos con el formato: "Nombre: [llave] -
Teléfono: [valor]".

Restricción: No utilices la impresión directa del diccionario completo
(print(diccionario)). Debes iterar sobre las estructuras utilizando un bucle para
darle formato limpio línea por línea.
"""

agenda = {}
print("Registre 3 contactos en la agenda\n")
for i in range(3):
    nombre = input(f"Ingrese el nombre del contacto ({i + 1}/3): ")
    telefono = input(f"Ingrese el numero de telefono del contacto ({i + 1}/3): ")

    agenda[nombre] = telefono


print("\n\nContactos de la agenda: ")
for nombre, telefono in agenda.items():
    print(f"Nombre: {nombre} - Teléfono: {telefono}")

# CON VERIFICACION DE CLAVES
"""
agenda = {}
print("Registre 3 contactos en la agenda\n")

for i in range(3):
    while True:
        nombre = input(f"Ingrese el nombre del contacto ({i + 1}/3): ")
        if nombre in agenda:
            print("¡Este nombre ya está registrado! Intenta con otro.")
        else:
            break  # Sale del while si el nombre es nuevo
            
    telefono = input(f"Ingrese el numero de telefono del contacto ({i + 1}/3): ")
    agenda[nombre] = telefono
"""
