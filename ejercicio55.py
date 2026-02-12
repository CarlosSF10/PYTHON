suma_total = 0
k = 1
terminos = 0

print("Calculando términos de la sumatoria...")

while True:
    termino_actual = (k**2 + 1) / k
    

    if suma_total + termino_actual > 1000:
        break 
    
    suma_total += termino_actual
    terminos += 1
    

    if k <= 5:
        print(f"k={k}: valor={termino_actual:.2f} | suma acumulada={suma_total:.2f}")
    
    k += 1

print(f"RESULTADOS FINALES:")
print(f"Número de términos necesarios: {terminos}")
print(f"Valor final de la sumatoria: {suma_total:.4f}")
print(f"Último k utilizado: {k-1}")