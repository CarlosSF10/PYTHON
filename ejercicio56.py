print("DIVISIÓN POR RESTAS SUCESIVAS")


dividendo = int(input("Ingrese el dividendo (el número a dividir): "))
divisor = int(input("Ingrese el divisor (entre cuánto dividir): "))


if divisor == 0:
    print("Error: No se puede dividir entre cero.")
else:

    dividendo_original = dividendo
    cociente = 0
    
    print(f"\nProceso de restas para {dividendo} / {divisor}:")

    while dividendo >= divisor:
        resultado_resta = dividendo - divisor
        print(f"{dividendo} - {divisor} = {resultado_resta}")
        
        dividendo = resultado_resta  
        cociente += 1              
        
    residuo = dividendo

    print("RESULTADOS FINALES:")
    print(f"Cociente (Nro. de restas): {cociente}")
    print(f"Residuo (Resto): {residuo}")
    print(f"Comprobación: ({divisor} * {cociente}) + {residuo} = {dividendo_original}")