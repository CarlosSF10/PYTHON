print("SISTEMA DE FACTURACIÓN: INTERESES Y DESCUENTOS")

while True:

    num_fac = input("\nNúmero de factura (o 'fin' para salir): ")
    if num_fac.lower() == 'fin':
        break
        
    nom_cli = input("Nombre del cliente: ")
    mon_fac = float(input("Monto de la factura ($): "))

    dias_transcurridos = int(input("Días transcurridos desde la compra: "))

    interes_mora = 0
    descuento_pronto_pago = 0

    if dias_transcurridos >= 60:

        interes_mora = mon_fac * 0.08
    elif 31 <= dias_transcurridos <= 59:

        interes_mora = mon_fac * 0.06
    elif dias_transcurridos < 15:
        descuento_pronto_pago = mon_fac * 0.02
    
    monto_total = mon_fac + interes_mora - descuento_pronto_pago

  
    print(f"RECIBO DE PAGO - FACTURA #{num_fac}")
    print(f"Cliente: {nom_cli}")
    print(f"Monto Original:    ${mon_fac:,.2f}")
    print(f"Interés de Mora:   +${interes_mora:,.2f}")
    print(f"Descuento Aplicado:-${descuento_pronto_pago:,.2f}")
    print(f"MONTO A CANCELAR:  ${monto_total:,.2f}")

print("\nProceso finalizado. Gracias por usar el sistema.")