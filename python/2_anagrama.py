"""
/*
 * Escribe una función que reciba dos palabras (String) y retorne
 * verdadero o falso (Bool) según sean o no anagramas.
 * - Un Anagrama consiste en formar una palabra reordenando TODAS
 *   las letras de otra palabra inicial.
 * - NO hace falta comprobar que ambas palabras existan.
 * - Dos palabras exactamente iguales no son anagrama.
 */
"""
def EsAnagrama(cadena1, cadena2):
    if cadena1 == cadena2:
        return False
    else:
        return sorted(cadena1) == sorted(cadena2)

palabra1 = input("Ingrese una palabra u oracion: ")
palabra2 = input("Ingrese otra palabra u oracion: ")

if EsAnagrama(palabra1, palabra2):
    print("\nLas palabras son anagramas")
else:
    print("\nLas palabras no son anagramas")
