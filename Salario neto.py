horas = float(input("Horas trabajadas: "))
precio = float(input("Precio por hora: "))

sueldo_base = horas * precio
salario_neto = sueldo_base * 0.80

print(f"El salario neto es: {salario_neto:.2f}")