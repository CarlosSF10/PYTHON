capital = float(input("Ingrese el capital actual: "))
prestamo = 0

if capital < 0:
    prestamo = 10000 - capital
    saldo_total = 10000
elif 0 <= capital <= 20000:
    prestamo = 20000 - capital
    saldo_total = 20000
else:
    prestamo = 0
    saldo_total = capital

equipo = 5000
mobiliario = 2000
resto = saldo_total - (equipo + mobiliario)

insumos = max(0, resto / 2)
incentivos = max(0, resto / 2)

print(f"\nPréstamo solicitado: ${prestamo}")
print(f"Destinado a Insumos: ${insumos}")
print(f"Destinado a Incentivos: ${incentivos}")