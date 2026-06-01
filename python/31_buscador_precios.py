"""
Crea un diccionario que simule un inventario de tienda (ej: {"manzana": 1.5, "pan":
1.0, "leche": 2.2}). Pide al usuario el nombre de un producto. Si el producto existe,
muestra su precio. Si no, indica que no se encuentra en el inventario.

Restricción: No uses el operador in de forma directa sobre el diccionario (if
producto in inventario). Extrae las llaves manualmente en un bucle o recorre
los elementos para validar la existencia.
"""

tienda = {"manzana": 1.5, "pan": 1.0, "leche": 2.2}

producto = input("Ingrese el nombre de un producto: ").lower()

EnInventario = False
for p in tienda:
    if producto == p:
        EnInventario = True
        break

if EnInventario:
    print(f"El valor del producto {producto} es {tienda[producto]}")
else:
    print("El producto ingresado no se encuentra en el inventario.")
