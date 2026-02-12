def generar_tabla_temperatura(inicio, fin, intervalo):
    print(f"\n{'Fahrenheit (°F)':<18} {'Celsius (°C)':<15} {'Kelvin (K)':<15} {'Rankine (°R)':<15}")
    print("-" * 65)
    

    for F in range(inicio, fin + 1, intervalo):
        C = 5 * (F - 32) / 9
        R = F + 459.67
        K = C + 273.15
        
        print(f"{F:<18.2f} {C:<15.2f} {K:<15.2f} {R:<15.2f}")


print("TABLA 1: De 28 a 54 °F (Intervalos de 1 °F)")
generar_tabla_temperatura(28, 54, 1)

print("\nTABLA 2: De 450 a 950 °F (Intervalos de 50 °F)")
generar_tabla_temperatura(450, 950, 50)

print("\nTABLA 3: De -50 a 250 °F (Intervalos de 10 °F)")
generar_tabla_temperatura(-50, 250, 10)