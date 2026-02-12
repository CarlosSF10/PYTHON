total_estados = 0
max_porc_prof_desemp_estado = -1.0
cod_estado_max_prof_desemp = ""

while True:
    cod_estado = input("Código de Estado (o 'fin'): ")
    if cod_estado.lower() == 'fin':
        break
    
    total_profesionales_estado = 0
    total_prof_desempleados_estado = 0
    
    while True:
        cod_ciudad = input(f"  Código Ciudad para Estado {cod_estado} (o 'est'): ")
        if cod_ciudad.lower() == 'est':
            break
        
        total_personas_ciudad = 0
        total_casos_especiales_ciudad = 0
        
        while True:
            cod_municipio = input(f"    Código Municipio para Ciudad {cod_ciudad} (o 'ciu'): ")
            if cod_municipio.lower() == 'ciu':
                break
            
            cant_casos_especiales_municipio = 0
            
            while True:
                edad_input = input("      Edad (o 'mun' para cerrar municipio): ")
                if edad_input.lower() == 'mun':
                    break
                
                edad = int(edad_input)
                nivel_edu = input("      Nivel (N/B/S/P): ").upper()
                situacion = input("      Situación (D/E): ").upper()
                
                total_personas_ciudad += 1
                
                if situacion == 'D' and nivel_edu == 'N' and edad > 25:
                    cant_casos_especiales_municipio += 1
                
                if nivel_edu == 'P':
                    total_profesionales_estado += 1
                    if situacion == 'D':
                        total_prof_desempleados_estado += 1
            
            print(f"Municipio {cod_municipio}: {cant_casos_especiales_municipio} casos especiales.")
            total_casos_especiales_ciudad += cant_casos_especiales_municipio

        if total_personas_ciudad > 0:
            porc_ciudad = (total_casos_especiales_ciudad / total_personas_ciudad) * 100
            if porc_ciudad > 50:
                print(f"CIUDAD CRÍTICA (>50%): {cod_ciudad}")

    if total_profesionales_estado > 0:
        porc_prof_des_estado = (total_prof_desempleados_estado / total_profesionales_estado) * 100
        if porc_prof_des_estado > max_porc_prof_desemp_estado:
            max_porc_prof_desemp_estado = porc_prof_des_estado
            cod_estado_max_prof_desemp = cod_estado

print(f"\nEstado con mayor porcentaje de profesionales desempleados: {cod_estado_max_prof_desemp} ({max_porc_prof_desemp_estado:.2f}%)")