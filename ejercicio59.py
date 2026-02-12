total_alumnos = 0
nota_menor_prog = 101 
suma_notas_prog = 0
cont_presentaron_prog = 0

presentaron_ingles = 0
no_presentaron_ingles = 0

presentaron_mate = 0
reprobaron_mate = 0

aprobaron_todas = 0

print("SISTEMA DE CONTROL DE NOTAS")
print("Para terminar, deje el nombre del alumno en blanco.")

while True:
    nombre = input("\nNombre del alumno: ")
    if nombre == "":
        break
    
    total_alumnos += 1
    
    print("Ingrese la nota o -1 si no presentó el examen:")
    
    n_mate = float(input("  Matemática: "))
    n_prog = float(input("  Programación: "))
    n_ing = float(input("  Inglés: "))

    if n_prog != -1:
        cont_presentaron_prog += 1
        suma_notas_prog += n_prog
        if n_prog < nota_menor_prog:
            nota_menor_prog = n_prog

    if n_ing == -1:
        no_presentaron_ingles += 1
    else:
        presentaron_ingles += 1

    if n_mate != -1:
        presentaron_mate += 1
        if n_mate < 50: 
            reprobaron_mate += 1

    if (n_mate >= 50 and n_prog >= 50 and n_ing >= 50):
        aprobaron_todas += 1


promedio_prog = suma_notas_prog / cont_presentaron_prog if cont_presentaron_prog > 0 else 0

porc_ingles = (no_presentaron_ingles / presentaron_ingles * 100) if presentaron_ingles > 0 else 0

porc_repro_mate = (reprobaron_mate / presentaron_mate * 100) if presentaron_mate > 0 else 0


print("REPORTE ACADÉMICO FINAL")
print(f"a. Nota menor en Programación: {nota_menor_prog if nota_menor_prog != 101 else 'N/A'}")
print(f"b. Porcentaje (No presentaron Inglés / Sí presentaron): {porc_ingles:.2f}%")
print(f"c. Alumnos que aprobaron todas las materias: {aprobaron_todas}")
print(f"d. Promedio general en Programación: {promedio_prog:.2f}")
print(f"e. Porcentaje reprobados Matemática (sobre los que presentaron): {porc_repro_mate:.2f}%")