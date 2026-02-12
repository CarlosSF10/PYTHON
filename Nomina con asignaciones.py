nombre = input("Nombre: ")
h_norm = float(input("Horas normales: "))
pago_norm = float(input("Pago hora normal: "))
h_ext = float(input("Horas extras: "))
hijos = int(input("Nro de hijos: "))

sueldo_base = (h_norm * pago_norm) + (h_ext * (pago_norm * 1.25))

asignaciones = 25000 + (hijos * 17300) + 18000
deducciones = sueldo_base * (0.05 + 0.02 + 0.07)
sueldo_neto = sueldo_base + asignaciones - deducciones

print(f"Asignaciones: {asignaciones:.2f} Bs.")
print(f"Deducciones: {deducciones:.2f} Bs.")
print(f"Sueldo Neto: {sueldo_neto:.2f} Bs.")