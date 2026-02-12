num_grupos = int(input("Ingrese la cantidad de grupos (g): "))
suma_promedios_grupos = 0

for i in range(1, num_grupos + 1):
    print(f"\n--- GRUPO {i} ---")
    num_alumnos = int(input(f"Cantidad de alumnos en el grupo {i}: "))
    suma_promedios_alumnos = 0
    
    for j in range(1, num_alumnos + 1):
        nombre_alumno = input(f"  Nombre del alumno {j}: ")
        num_materias = int(input(f"  Cantidad de materias de {nombre_alumno}: "))
        suma_promedios_materias = 0
        
        for k in range(1, num_materias + 1):
            print(f"    Materia {k}:")
            suma_notas = 0
            for n in range(1, 4):
                nota = float(input(f"      Calificación {n}: "))
                suma_notas += nota
            
            promedio_materia = suma_notas / 3
            suma_promedios_materias += promedio_materia
            
        promedio_alumno = suma_promedios_materias / num_materias
        suma_promedios_alumnos += promedio_alumno
        print(f"  > PROMEDIO DE {nombre_alumno}: {promedio_alumno:.2f}")
        
    promedio_grupo = suma_promedios_alumnos / num_alumnos
    suma_promedios_grupos += promedio_grupo
    print(f"\n>> PROMEDIO DEL GRUPO {i}: {promedio_grupo:.2f}")

promedio_general = suma_promedios_grupos / num_grupos

print(f"PROMEDIO GENERAL DE LOS GRUPOS: {promedio_general:.2f}")
