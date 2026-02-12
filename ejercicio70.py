total_dias = 0
suma_max = 0
suma_min = 0
errores = 0

while True:
    t_max = float(input("Temperatura Máxima: "))
    t_min = float(input("Temperatura Mínima: "))
    
    if t_max == 0 and t_min == 0:
        break
    
    total_dias += 1
    
    if not (14 <= t_max <= 30) or not (14 <= t_min <= 30):
        errores += 1
    
    suma_max += t_max
    suma_min += t_min

if total_dias > 0:
    media_max = suma_max / total_dias
    media_min = suma_min / total_dias
    porcentaje_errores = (errores / total_dias) * 100
    
    print(f"\ng. Número de días proporcionados: {total_dias}")
    print(f"h. Media de temperaturas máximas: {media_max:.2f}°C")
    print(f"   Media de temperaturas mínimas: {media_min:.2f}°C")
    print(f"i. Número de errores ingresados: {errores}")
    print(f"j. Porcentaje de errores: {porcentaje_errores:.2f}%")
else:
    print("No se ingresaron datos suficientes.")