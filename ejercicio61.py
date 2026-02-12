print("MÉTODO DE MULTIPLICACIÓN RUSA")


multiplicador = int(input("Ingrese el multiplicador (A): "))
multiplicando = int(input("Ingrese el multiplicando (B): "))


a_original = multiplicador
b_original = multiplicando

suma_total = 0

print(f"\n{'Multiplicador':<15} | {'Multiplicando':<15} | {'¿Es impar?':<10}")


while multiplicador >= 1:
    es_impar = multiplicador % 2 != 0
    
    if es_impar:
        suma_total += multiplicando
        estado_impar = "SÍ (Sumar)"
    else:
        estado_impar = "NO"
    
    print(f"{multiplicador:<15} | {multiplicando:<15} | {estado_impar:<10}")
    
    multiplicador = multiplicador // 2
    multiplicando = multiplicando * 2

print(f"Resultado final de {a_original} x {b_original} = {suma_total}")