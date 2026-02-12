total_alumnos = 0

cont_mujeres = 0; suma_edad_mujeres = 0; muj_solteras = 0
cont_hombres = 0; suma_edad_hombres = 0; hom_solteros = 0


cont_civil = [0] * 4 
nombres_civil = ["Soltero/a", "Casado/a", "Divorciado/a", "Viudo/a"]


cont_especialidad = [0] * 4
nombres_especialidad = ["Sistemas", "Civil", "Mecánica", "Industrial"]


mujeres_adultas = 0 
hombres_jovenes = 0 

print("SISTEMA DE ENCUESTA UNIVERSITARIA")
print("Deje la edad en 0 para finalizar.")
print("-" * 40)

while True:
    edad = int(input("\nEdad: "))
    if edad == 0: break
    
    sexo = int(input("Sexo (1: Mujer, 2: Hombre): "))
    civil = int(input("Estado Civil (1:Soltero, 2:Casado, 3:Divorciado, 4:Viudo): "))
    especialidad = int(input("Especialidad (1:Sistemas, 2:Civil, 3:Mecánica, 4:Industrial): "))
    
    total_alumnos += 1
    
    if sexo == 1: # Mujer
        cont_mujeres += 1
        suma_edad_mujeres += edad
        if civil == 1: muj_solteras += 1
        if edad > 21: mujeres_adultas += 1
    else: # Hombre
        cont_hombres += 1
        suma_edad_hombres += edad
        if civil == 1: hom_solteros += 1
        if 17 < edad < 21: hombres_jovenes += 1
        
    cont_civil[civil - 1] += 1
    cont_especialidad[especialidad - 1] += 1


print("RESULTADOS DE LA ENCUESTA")

prom_m = suma_edad_mujeres / cont_mujeres if cont_mujeres > 0 else 0
prom_h = suma_edad_hombres / cont_hombres if cont_hombres > 0 else 0
print(f"a. Promedio edad Mujeres: {prom_m:.2f}")
print(f"b. Promedio edad Hombres: {prom_h:.2f}")
print(f"c. Cantidad: Mujeres ({cont_mujeres}), Hombres ({cont_hombres})")

print("\nd. Porcentaje por Estado Civil:")
for i in range(4):
    porc = (cont_civil[i] / total_alumnos * 100) if total_alumnos > 0 else 0
    print(f"   - {nombres_civil[i]}: {porc:.2f}%")

print("\ne. Alumnos por Especialidad:")
for i in range(4):
    porc = (cont_especialidad[i] / total_alumnos * 100) if total_alumnos > 0 else 0
    print(f"   - {nombres_especialidad[i]}: {cont_especialidad[i]} ({porc:.2f}%)")

p_muj_ad = (mujeres_adultas / total_alumnos * 100) if total_alumnos > 0 else 0
p_hom_jo = (hombres_jovenes / total_alumnos * 100) if total_alumnos > 0 else 0
print(f"\nf. Porcentaje Mujeres Adultas (>21): {p_muj_ad:.2f}%")
print(f"g. Porcentaje Hombres Jóvenes (18-20): {p_hom_jo:.2f}%")
print(f"h. Solteros: Hombres ({hom_solteros}), Mujeres ({muj_solteras})")