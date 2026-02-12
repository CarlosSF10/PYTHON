print("SISTEMA DE COBRANZA BANCARIA NACIONAL")
fecha_actual = input("Ingrese la fecha de corte (dd/mm/aaaa): ")

total_nacional_deuda = 0
maximo_deuda_agencia_nacional = -1.0
cantidad_agencias_nacional = 0
suma_maximos_agencias = 0

while True:
    cod_estado = input("Código de Estado (o 'fin' para terminar): ")
    if cod_estado.lower() == 'fin':
        break
    
    deuda_total_estado = 0
    max_deuda_agencia_estado = -1.0
    min_deuda_agencia_estado = float('inf')
    cod_agencia_max_estado = ""
    cod_agencia_min_estado = ""
    
    while True:
        cod_agencia = input(f"  Código de Agencia para Estado {cod_estado} (o 'est' para cerrar estado): ")
        if cod_agencia.lower() == 'est':
            break
        
        cantidad_agencias_nacional += 1
        deuda_total_agencia = 0
        cant_clientes_agencia = 0
        max_deuda_cliente_agencia = -1.0
        cod_cliente_max_agencia = ""
        
        while True:
            cod_cliente = input(f"    Código de Cliente (o 'age' para cerrar agencia): ")
            if cod_cliente.lower() == 'age':
                break
            
            nombre_cli = input("    Nombre: ")
            dir_cli = input("    Dirección: ")
            
            cant_pagares_cli = 0
            deuda_total_cli = 0
            
            print(f"\n--- RECIBO DE PAGO: {cod_cliente} ---")
            print(f"Nombre: {nombre_cli} | Dirección: {dir_cli}")
            print(f"Estado: {cod_estado} | Agencia: {cod_agencia}")
            print("-" * 30)
            
            while True:
                num_pagare = input("      Nro Pagaré (o 'cli' para cerrar cliente): ")
                if num_pagare.lower() == 'cli':
                    break
                
                fec_venc = input("      Vencimiento (dd/mm/aaaa): ")
                monto_pagare = float(input("      Monto $: "))
                
                cant_pagares_cli += 1
                deuda_total_cli += monto_pagare
                print(f"      ID: {num_pagare} | Vence: {fec_venc} | $: {monto_pagare:.2f}")

            print("-" * 30)
            print(f"Pagarés pendientes: {cant_pagares_cli}")
            print(f"Total deuda cliente: {deuda_total_cli:.2f}")
            print("-" * 30 + "\n")
            
            cant_clientes_agencia += 1
            deuda_total_agencia += deuda_total_cli
            
            if deuda_total_cli > max_deuda_cliente_agencia:
                max_deuda_cliente_agencia = deuda_total_cli
                cod_cliente_max_agencia = cod_cliente

        print(f"\n>>> REPORTE AGENCIA {cod_agencia}:")
        print(f"Estado: {cod_estado}")
        print(f"Clientes con deuda: {cant_clientes_agencia}")
        print(f"Total adeudado agencia: {deuda_total_agencia:.2f}")
        print(f"Cliente con mayor deuda: {cod_cliente_max_agencia}")
        
        deuda_total_estado += deuda_total_agencia
        suma_maximos_agencias += max_deuda_cliente_agencia
        
        if deuda_total_agencia > max_deuda_agencia_estado:
            max_deuda_agencia_estado = deuda_total_agencia
            cod_agencia_max_estado = cod_agencia
        
        if deuda_total_agencia < min_deuda_agencia_estado:
            min_deuda_agencia_estado = deuda_total_agencia
            cod_agencia_min_estado = cod_agencia

    print(f"\n*** REPORTE ESTADO {cod_estado}:")
    print(f"Total adeudado en estado: {deuda_total_estado:.2f}")
    print(f"Agencia mayor deuda: {cod_agencia_max_estado}")
    print(f"Agencia menor deuda: {cod_agencia_min_estado}")

if cantidad_agencias_nacional > 0:
    promedio_maximos = suma_maximos_agencias / cantidad_agencias_nacional
    print(f"\n--- RESUMEN NACIONAL ---")
    print(f"Monto promedio de deudas máximas por agencia: {promedio_maximos:.2f}")