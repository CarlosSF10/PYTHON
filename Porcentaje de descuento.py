pvp = float(input("Precio de venta al público (PVP): "))
pagado = float(input("Precio pagado: "))

descuento = ((pvp - pagado) / pvp) * 100
print(f"El porcentaje de descuento aplicado fue: {descuento:.2f}%")