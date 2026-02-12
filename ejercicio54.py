TOTAL_CUESTIONARIOS = 64
TOTAL_PREGUNTAS = 23

suma_promedios_totales = 0
mejor_promedio = -1  
peor_promedio = 6    

id_mejor = 0
id_peor = 0

cont_inferior_3 = 0
cont_superior_4 = 0
cont_rango_especial = 0 

print("SISTEMA DE PROCESAMIENTO DE CUESTIONARIOS")

for i in range(1, TOTAL_CUESTIONARIOS + 1):
    print(f"\n--- Cuestionario Nro. {i} ---")
    suma_puntos_instrumento = 0
    
    for j in range(1, TOTAL_PREGUNTAS + 1):
        while True: 
            v = int(input(f"  Valor pregunta {j} (1-5): "))
            if 1 <= v <= 5:
                suma_puntos_instrumento += v
                break
            else:
                print("  ¡Error! El valor debe estar entre 1 y 5.")

    promedio_actual = suma_puntos_instrumento / TOTAL_PREGUNTAS
    suma_promedios_totales += promedio_actual
    
    print(f"  > Promedio del instrumento: {promedio_actual:.2f}")


    if promedio_actual > mejor_promedio:
        mejor_promedio = promedio_actual
        id_mejor = i
    
    if promedio_actual < peor_promedio:
        peor_promedio = promedio_actual
        id_peor = i


    if promedio_actual < 3:
        cont_inferior_3 += 1
    elif promedio_actual > 4:
        cont_superior_4 += 1

    if 4.5 <= promedio_actual <= 5:
        cont_rango_especial += 1


media_general = suma_promedios_totales / TOTAL_CUESTIONARIOS


if cont_superior_4 > 0:
    porcentaje_d = (cont_inferior_3 / cont_superior_4) * 100
else:
    porcentaje_d = 0 

porcentaje_e = (cont_rango_especial / TOTAL_CUESTIONARIOS) * 100


print("REPORTE FINAL DE LA INVESTIGACIÓN")
print(f"a. Promedio general de todos los cuestionarios: {media_general:.2f}")
print(f"b. Promedio más alto: {mejor_promedio:.2f} (Instrumento #{id_mejor})")
print(f"c. Promedio más bajo: {peor_promedio:.2f} (Instrumento #{id_peor})")
print(f"d. Relación (Inf. 3 vs Sup. 4): {porcentaje_d:.2f}%")
print(f"e. Porcentaje con promedio entre 4.5 y 5: {porcentaje_e:.2f}%")