meta_semanal = int(input("Ingrese la meta de unidades por semana: "))

total_obreros = 0
obreros_cumplieron = 0
suma_produccion_total = 0
max_produccion = -1
nombre_max_productor = ""

while True:
    nombre = input("\nNombre del obrero (o 'fin' para terminar): ")
    if nombre.lower() == 'fin':
        break
    
    total_semanal_obrero = 0
    total_obreros += 1
    
    for dia in range(1, 7):
        produccion_dia = int(input(f"  Producción día {dia}: "))
        total_semanal_obrero += produccion_dia
    
    porcentaje_individual = (total_semanal_obrero / meta_semanal) * 100
    
    print(f"Obrero: {nombre}")
    print(f"Total producido: {total_semanal_obrero} unidades")
    print(f"Porcentaje de la meta: {porcentaje_individual:.2f}%")
    
    if total_semanal_obrero >= meta_semanal:
        obreros_cumplieron += 1
        
    if total_semanal_obrero > max_produccion:
        max_produccion = total_semanal_obrero
        nombre_max_productor = nombre
        
    suma_produccion_total += total_semanal_obrero

if total_obreros > 0:
    porcentaje_exito_general = (obreros_cumplieron / total_obreros) * 100
    promedio_bloquera = suma_produccion_total / total_obreros
    
    print("\n" + "="*40)
    print("REPORTE GENERAL DE LA SEMANA")
    print("="*40)
    print(f"Obreros que alcanzaron la meta: {porcentaje_exito_general:.2f}%")
    print(f"Mejor productor: {nombre_max_productor} ({max_produccion} unidades)")
    print(f"Promedio de producción por obrero: {promedio_bloquera:.2f} unidades")
else:
    print("No se registraron datos.")