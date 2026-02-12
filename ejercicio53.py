total_nomina = 0
suma_edades = 0
extranjeros_edad_impar = 0

venezolanos_tipo1 = 0
venezolanos_tipo2 = 0
venezolanos_tipo3 = 0

M = int(input("Ingrese la cantidad de empleados a procesar: "))

for i in range(1, M + 1):
    print(f"\n--- Datos del Empleado {i} ---")
    nombre = input("Nombre: ")
    nacionalidad = input("Nacionalidad (V/E): ").upper()
    edad = int(input("Edad: "))
    tipo = int(input("Tipo de empleado (1, 2, 3): "))
    horas = float(input("Horas trabajadas: "))

    if tipo == 1:
        pago_hora = 5000
    elif tipo == 2:
        pago_hora = 10000
    else:
        pago_hora = 15000
    
    sueldo_basico = horas * pago_hora

    seguro_social = 0
    if sueldo_basico > 100000:
        seguro_social = sueldo_basico * 0.03
    
    sueldo_neto = sueldo_basico - seguro_social

    if nacionalidad == "V":
        if tipo == 1: venezolanos_tipo1 += 1
        elif tipo == 2: venezolanos_tipo2 += 1
        elif tipo == 3: venezolanos_tipo3 += 1

    if nacionalidad == "E" and edad % 2 != 0:
        extranjeros_edad_impar += 1

    suma_edades += edad
    total_nomina += sueldo_neto


    print(f"Sueldo Bruto: Bs. {sueldo_basico:,.2f}")
    print(f"Descuento S.S.: Bs. {seguro_social:,.2f}")
    print(f"Total a Pagar: Bs. {sueldo_neto:,.2f}")

promedio_edad = suma_edades / M if M > 0 else 0


print("REPORTE GENERAL DE NÓMINA")
print(f"Venezolanos Tipo 1: {venezolanos_tipo1}")
print(f"Venezolanos Tipo 2: {venezolanos_tipo2}")
print(f"Venezolanos Tipo 3: {venezolanos_tipo3}")
print(f"Extranjeros con edad impar: {extranjeros_edad_impar}")
print(f"Promedio de edad de empleados: {promedio_edad:.2f} años")
print(f"TOTAL GENERAL A PAGAR (Nómina): Bs. {total_nomina:,.2f}")