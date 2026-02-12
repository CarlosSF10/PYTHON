poblacion_total_pais = int(input("Ingrese la población total del país: "))

suma_poblacion_5_estados = 0
mayor_poblacion = -1
menor_poblacion = float('inf')
nombre_mayor = ""
nombre_menor = ""

for i in range(1, 6):
    nombre_estado = input(f"\nNombre del Estado {i}: ")
    num_municipios = int(input(f"Cantidad de municipios en {nombre_estado}: "))
    
    poblacion_estado = 0
    for j in range(1, num_municipios + 1):
        habitantes_municipio = int(input(f"  Habitantes municipio {j}: "))
        poblacion_estado += habitantes_municipio
    
    suma_poblacion_5_estados += poblacion_estado
    
    if poblacion_estado > mayor_poblacion:
        mayor_poblacion = poblacion_estado
        nombre_mayor = nombre_estado
        
    if poblacion_estado < menor_poblacion:
        menor_poblacion = poblacion_estado
        nombre_menor = nombre_estado

promedio_habitantes = suma_poblacion_5_estados / 5
porcentaje_respecto_pais = (suma_poblacion_5_estados / poblacion_total_pais) * 100

print("\n" + "="*40)
print("REPORTE DEMOGRÁFICO")
print("="*40)
print(f"a. Estado con mayor población: {nombre_mayor} ({mayor_poblacion} hab.)")
print(f"b. Estado con menor población: {nombre_menor} ({menor_poblacion} hab.)")
print(f"c. Porcentaje de los 5 estados respecto al país: {porcentaje_respecto_pais:.2f}%")
print(f"d. Promedio de habitantes por Estado: {promedio_habitantes:.2f}")