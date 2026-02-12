print("SISTEMA DE CÁLCULO DE NÓMINA")
print("=" * 40)

while True:
    nombre = input("\nNombre del trabajador (o 'fin' para terminar): ")
    if nombre.lower() == 'fin':
        break
        
    cedula = input("Cédula: ")
    
    print("Tipo de empleado:")
    print(" 1. Obrero")
    print(" 2. Administrativo")
    print(" 3. Ejecutivo")
    tipo = int(input("Seleccione una opción (1-3): "))
    
    hijos = int(input("Cantidad de hijos: "))
    asistencia = float(input("Porcentaje de asistencia (0-100): "))


    if tipo == 1:
        sueldo_basico = 100000
    elif tipo == 2:
        sueldo_basico = 165500
    else:
        sueldo_basico = 250000


    hijos_validos = hijos if hijos <= 5 else 5
    asignacion_hijos = sueldo_basico * (0.10 * hijos_validos)
    
    asignacion_asistencia = 0
    if asistencia > 95:
        asignacion_asistencia = sueldo_basico * 0.05

    deduccion_caja = sueldo_basico * 0.10
    deduccion_seguro = sueldo_basico * 0.02

    sueldo_neto = sueldo_basico + asignacion_hijos + asignacion_asistencia - deduccion_caja - deduccion_seguro


    print(f"REGISTRO DE PAGO")
    print(f"Nombre:           {nombre}")
    print(f"Cédula:           {cedula}")
    print(f"Sueldo Básico:    {sueldo_basico:>12.2f}")
    print(f"Caja de Ahorros: -{deduccion_caja:>12.2f}")
    print(f"Seguro Social:   -{deduccion_seguro:>12.2f}")
    print(f"Asig. Hijos:     +{asignacion_hijos:>12.2f}")
    print(f"Asig. Asistencia:+{asignacion_asistencia:>12.2f}")
    print("-" * 40)
    print(f"SUELDO NETO:      {sueldo_neto:>12.2f}")
    print("-" * 40)

print("\nProceso de nómina finalizado.")