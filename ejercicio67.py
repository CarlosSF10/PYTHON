deuda_total = 12775
pago_actual = 100
diferencia = 125
numero_pagos = 0

print(f"{'Nro Pago':<10} | {'Monto Pago':<12} | {'Deuda Pendiente':<15}")
print("-" * 45)

while deuda_total > 0:
    numero_pagos += 1
    
    if pago_actual > deuda_total:
        pago_actual = deuda_total
        
    deuda_total -= pago_actual
    
    print(f"{numero_pagos:<10} | {pago_actual:<12} | {deuda_total:<15}")
    
    if deuda_total > 0:
        ultimo_pago_realizado = pago_actual
        pago_actual += diferencia

print("-" * 45)
print(f"Número de pagos realizados: {numero_pagos}")
print(f"Monto del último pago: {ultimo_pago_realizado + diferencia}")