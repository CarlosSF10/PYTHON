PVP1 = 50.0
PVP2 = 75.0
PVP3 = 100.0

total_sucursales = 0
sucursales_meta_alcanzada = 0

while True:
    cod_sucursal = int(input())
    if cod_sucursal <= 0:
        break
    
    descripcion_suc = input()
    meta_esperada = float(input())
    
    total_sucursales += 1
    monto_total_sucursal = 0
    
    max_comision_punto = -1.0
    cod_punto_max_comision = 0
    
    while True:
        cod_punto = int(input())
        if cod_punto <= 0:
            break
            
        num_vendedores = int(input())
        
        unidades_p1 = int(input())
        unidades_p2 = int(input())
        unidades_p3 = int(input())
        
        venta_bruta = (unidades_p1 * PVP1) + (unidades_p2 * PVP2) + (unidades_p3 * PVP3)
        comision_total = venta_bruta * 0.10
        monto_neto = venta_bruta - comision_total
        total_unidades_punto = unidades_p1 + unidades_p2 + unidades_p3
        
        menor_unidades = unidades_p1
        cod_menor_prod = 1
        if unidades_p2 < menor_unidades:
            menor_unidades = unidades_p2
            cod_menor_prod = 2
        if unidades_p3 < menor_unidades:
            menor_unidades = unidades_p3
            cod_menor_prod = 3
            
        print(f"Punto: {cod_punto} | Unidades: {total_unidades_punto}")
        print(f"Neto: {monto_neto:.2f} | Comisión: {comision_total:.2f}")
        print(f"Producto menos vendido: {cod_menor_prod}")
        
        monto_total_sucursal += venta_bruta
        
        if comision_total > max_comision_punto:
            max_comision_punto = comision_total
            cod_punto_max_comision = cod_punto

    porcentaje_meta = (monto_total_sucursal / meta_esperada) * 100
    if monto_total_sucursal >= meta_esperada:
        sucursales_meta_alcanzada += 1
        
    print(f"Sucursal: {cod_sucursal} | {descripcion_suc}")
    print(f"Total Vendido: {monto_total_sucursal:.2f}")
    print(f"Meta alcanzada: {porcentaje_meta:.2f}%")
    print(f"Punto mayor comisión: {cod_punto_max_comision} ({max_comision_punto:.2f})")

if total_sucursales > 0:
    porc_exito_nacional = (sucursales_meta_alcanzada / total_sucursales) * 100
    print(f"Sucursales que cumplieron meta: {porc_exito_nacional:.2f}%")