total_empresas = 0
cont_agricolas = 0
cont_mineras_total = 0
cont_mineras_sur = 0


suma_trabajadores = [0] * 5
cont_actividad = [0] * 5

industriales_por_zona = [0] * 4

print("SISTEMA DE REGISTRO DE EMPRESAS")
print("Escriba '0' en actividad para finalizar.")

while True:
    actividad = int(input("\nActividad (1-5): "))
    if actividad == 0: break
    
    localizacion = int(input("Localización (1-4): "))
    num_trabajadores = int(input("Número de trabajadores: "))
    
    total_empresas += 1
    
    if actividad == 1:
        cont_agricolas += 1

    if actividad == 3:
        cont_mineras_total += 1
        if localizacion == 2: 
            cont_mineras_sur += 1
            
    if 1 <= actividad <= 5:
        suma_trabajadores[actividad-1] += num_trabajadores
        cont_actividad[actividad-1] += 1
        
    if actividad == 2:
        industriales_por_zona[localizacion-1] += 1

print("REPORTE ESTADÍSTICO")

p_agricola = (cont_agricolas / total_empresas * 100) if total_empresas > 0 else 0
print(f"i. Porcentaje de empresas agrícolas: {p_agricola:.2f}%")

p_minera_sur = (cont_mineras_sur / cont_mineras_total * 100) if cont_mineras_total > 0 else 0
print(f"ii. Porcentaje mineras del sur respecto al total mineras: {p_minera_sur:.2f}%")

actividades_nombres = ["Agrícola", "Industrial", "Minera", "Pesquera", "Otra"]
print("iii. Promedio de trabajadores por actividad:")
for i in range(5):
    promedio = suma_trabajadores[i] / cont_actividad[i] if cont_actividad[i] > 0 else 0
    print(f"   - {actividades_nombres[i]}: {promedio:.2f}")

zonas = ["Norte", "Sur", "Este", "Oeste"]
max_ind = max(industriales_por_zona)
if max_ind > 0:
    idx_max = industriales_por_zona.index(max_ind)
    print(f"iv. Localización con más industriales: {zonas[idx_max]} ({max_ind} empresas)")
else:
    print("iv. No se registraron empresas industriales.")