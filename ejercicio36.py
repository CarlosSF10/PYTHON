def desglosar_billetes(cantidad):
    billetes = [50000, 20000, 10000, 5000, 2000, 1000, 500, 100, 50, 20, 10]
    print(f"Desglose para Bs. {cantidad}:")
    
    for billete in billetes:
        if cantidad >= billete:
            num_billetes = cantidad // billete
            cantidad = cantidad % billete
            print(f"- {num_billetes} billete(s) de Bs. {billete}")
    
    if cantidad > 0:
        print(f"Sobrante que no se puede desglosar: Bs. {cantidad}")

monto = int(input("Ingrese la cantidad en Bolívares: "))
desglosar_billetes(monto)

