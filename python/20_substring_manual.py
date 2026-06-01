"""
Pide una cadena de texto, un índice de inicio (entero) y un índice de fin
(entero). Imprime la subcadena que se encuentra entre esos dos índices.

Restricción: Prohibido usar el recorte directo de Python (cadena[inicio:fin]).
Debes extraer los caracteres recorriendo los índices solicitados.
"""

cadena = input("Ingresa texto: ")
while True:

    inicio = int(input("Digita el indice de inicio: "))
    if inicio >= len(cadena) or inicio < 0:
        print("\nIndice de inicio invalido\n")
        continue
    
    fin = int(input("Digita el indice de fin: "))
    if fin >= len(cadena) or fin < inicio:
        print("\nIndice de fin invalido")
        continue
    
    break

subcadena = ""
for i in range(inicio, fin):
    subcadena += cadena[i]

print(f"\nLa subcadena entre ambos indices es: '{subcadena}'")

# SOLUCION EARLY RETURN
"""
def validar_indices(inicio, fin, largo_cadena):
    # Aplicamos Early Return para sacarnos de encima los errores primero
    if inicio < 0 or inicio >= largo_cadena:
        print("\nÍndice de inicio inválido\n")
        return False
        
    if fin < inicio or fin > largo_cadena: 
        # Nota: 'fin' sí puede ser igual a largo_cadena en range()
        print("\nÍndice de fin inválido\n")
        return False
        
    return True # El "camino feliz": todo está correcto

# --- Flujo Principal ---
cadena = input("Ingresa texto: ")
largo = len(cadena)

while True:
    inicio = int(input("Digita el índice de inicio: "))
    fin = int(input("Digita el índice de fin: "))
    
    if validar_indices(inicio, fin, largo):
        break # Si son válidos, rompemos el bucle

# Tu lógica original del for (que está perfecta)
subcadena = ""
for i in range(inicio, fin):
    subcadena += cadena[i]

print(f"\nLa subcadena entre ambos índices es: '{subcadena}'")
"""
