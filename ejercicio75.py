for i in range(1, 6):
    print(f"\nMiembro número {i}")
    peso_anterior = float(input("Ingrese su peso de la última reunión (kg): "))
    
    suma_basculas = 0
    for j in range(1, 11):
        lectura = float(input(f"  Lectura de la báscula {j} (kg): "))
        suma_basculas += lectura
    
    peso_actual_promedio = suma_basculas / 10
    diferencia = peso_actual_promedio - peso_anterior
    
    if diferencia > 0:
        print(f"RESULTADO: SUBIÓ {diferencia:.2f} kilos.")
    elif diferencia < 0:
        print(f"RESULTADO: BAJÓ {abs(diferencia):.2f} kilos.")
    else:
        print("RESULTADO: SE MANTIENE en el mismo peso.")