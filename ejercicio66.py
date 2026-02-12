total_pasajeros_dia = 0
pasajeros_sin_pago_dia = 0

print("SISTEMA DE GESTIÓN DE EQUIPAJE - AEROLÍNEA")
print("=" * 50)

while True:
    num_vuelo = input("\nNúmero de vuelo (o 'fin' para terminar el día): ")
    if num_vuelo.lower() == 'fin':
        break
    

    monto_total_vuelo = 0
    max_peso_total_vuelo = -1
    min_peso_total_vuelo = 999999
    

    nombre_max_vuelo = ""; codigo_max_vuelo = ""
    nombre_min_vuelo = ""; codigo_min_vuelo = ""


    while True:
        nombre = input("\n  Nombre del pasajero (o 'vuelo' para cerrar este vuelo): ")
        if nombre.lower() == 'vuelo':
            break
        
        codigo_abordo = input("  Código de abordo: ")
        total_kilos_pasajero = 0
        monto_pasajero = 0
        

        max_peso_maleta = -1
        codigo_maleta_mayor = ""
        
        total_pasajeros_dia += 1
        
   
        while True:
            cod_maleta = input("    Código de maleta (o 'listo' para terminar maletas): ")
            if cod_maleta.lower() == 'listo':
                break
            
            peso_maleta = float(input("    Peso de la maleta (kg): "))
            total_kilos_pasajero += peso_maleta
            
     
            if peso_maleta > max_peso_maleta:
                max_peso_maleta = peso_maleta
                codigo_maleta_mayor = cod_maleta
            
   
            if 1 <= peso_maleta <= 3:
                tarifa = 0
            elif 3.01 <= peso_maleta <= 6:
                tarifa = 600
            elif 6.01 <= peso_maleta <= 9:
                tarifa = 1200
            elif 9.01 <= peso_maleta <= 12:
                tarifa = 1500
            elif 12.01 <= peso_maleta <= 15:
                tarifa = 2000
            else: 
                tarifa = 2500
            
            monto_pasajero += tarifa

  
        print(f"\n  [RESUMEN PASAJERO]")
        print(f"  Vuelo: {num_vuelo} | Código: {codigo_abordo} | Nombre: {nombre}")
        print(f"  Total kg: {total_kilos_pasajero:.2f} | Monto a pagar: ${monto_pasajero}")
        
    
        print(f"  Maleta más pesada: {codigo_maleta_mayor} ({max_peso_maleta} kg)")

      
        monto_total_vuelo += monto_pasajero
        if monto_pasajero == 0:
            pasajeros_sin_pago_dia += 1

        if total_kilos_pasajero > max_peso_total_vuelo:
            max_peso_total_vuelo = total_kilos_pasajero
            nombre_max_vuelo = nombre
            codigo_max_vuelo = codigo_abordo
            
        if total_kilos_pasajero < min_peso_total_vuelo:
            min_peso_total_vuelo = total_kilos_pasajero
            nombre_min_vuelo = nombre
            codigo_min_vuelo = codigo_abordo

  
    print(f"REPORTES VUELO: {num_vuelo}")
  
    print(f"Mayor peso total: {nombre_max_vuelo} ({codigo_max_vuelo}) - {max_peso_total_vuelo} kg")
    print(f"Menor peso total: {nombre_min_vuelo} ({codigo_min_vuelo}) - {min_peso_total_vuelo} kg")
    print(f"MONTO TOTAL CANCELADO EN EL VUELO: ${monto_total_vuelo}")
    print("-"*40)


if total_pasajeros_dia > 0:
    porcentaje_sin_pago = (pasajeros_sin_pago_dia / total_pasajeros_dia) * 100
    print(f"\nv. Porcentaje total de pasajeros que no pagaron equipaje: {porcentaje_sin_pago:.2f}%")