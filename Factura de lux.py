lectura_ant = float(input("Lectura anterior: "))
lectura_act = float(input("Lectura actual: "))
costo_kv = float(input("Costo por kilovatio: "))

total = (lectura_act - lectura_ant) * costo_kv
print(f"Monto total a pagar: {total:.2f}")