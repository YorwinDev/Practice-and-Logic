"""
Dado un diccionario con nombres de alumnos y sus calificaciones finales (ej:
{"Ana": 85, "Luis": 58, "Carlos": 90, "Marta": 61, "Pedro": 45}), genera un nuevo
diccionario que contenga únicamente a los alumnos que hayan aprobado
(calificación mayor o igual a 60).

Restricción: Prohibido usar métodos de borrado directo. Debes recorrer el
diccionario original y transferir los elementos que cumplan la condición a un
diccionario vacío.
"""

alumnos = {"Ana": 85, "Luis": 58, "Carlos": 90, "Marta": 61, "Pedro": 45}

aprobados = {}

for alumno in alumnos:
    if alumnos[alumno] >= 60:
        aprobados[alumno] = alumnos[alumno]

print("\nAlumnos con calificacion mayor o igual a 60: \n")
print(aprobados)

# SOLUCION CON .items()
"""
alumnos = {"Ana": 85, "Luis": 58, "Carlos": 90, "Marta": 61, "Pedro": 45}
aprobados = {}

# Al usar .items(), extraes nombre y nota al mismo tiempo
for nombre, nota in alumnos.items():
    if nota >= 60:
        aprobados[nombre] = nota

print("Alumnos aprobados:", aprobados)
"""
# SOLUCION CON COMPRENSION DE DICCIONARIOS
"""
alumnos = {"Ana": 85, "Luis": 58, "Carlos": 90, "Marta": 61, "Pedro": 45}

# Se lee: guarda {nombre: nota} para cada nombre y nota en alumnos si la nota es >= 60
aprobados = {nombre: nota for nombre, nota in alumnos.items() if nota >= 60}

print("Alumnos aprobados:", aprobados)
"""
