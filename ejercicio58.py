print("CÁLCULO DE CAPITAL ACUMULADO (INTERÉS DIARIO)")

capital = float(input("Ingrese el capital a depositar ($): "))
tasa_porcentaje = float(input("Ingrese la tasa de interés anual (%): "))
semanas = int(input("Ingrese la duración del depósito en semanas: "))


tasa_decimal = tasa_porcentaje / 100
total_dias = semanas * 7

capital_acumulado = capital

print(f"\nProcesando el depósito por {total_dias} días...")

for dia in range(1, total_dias + 1):
    interes_del_dia = (tasa_decimal * capital) / 365
    capital_acumulado += interes_del_dia
    
    if dia <= 3:
        print(f"Día {dia}: Interés ganado: ${interes_del_dia:.4f} | Acumulado: ${capital_acumulado:.2f}")


print(f"RESUMEN DEL DEPÓSITO:")
print(f"Capital inicial: ${capital:,.2f}")
print(f"Tiempo total:    {total_dias} días")
print(f"Interés total ganado: ${capital_acumulado - capital:,.2f}")
print(f"CAPITAL TOTAL FINAL:  ${capital_acumulado:,.2f}")