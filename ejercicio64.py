suma_acumulada = 0
denominador = 1 
n_terminos = 0

print("PROCESANDO SERIE GEOMÉTRICA")

while suma_acumulada < 1.99:

    termino_actual = 1 / denominador
    

    suma_acumulada += termino_actual
    n_terminos += 1
    

    print(f"Término {n_terminos}: {termino_actual:<10.6f} | Suma: {suma_acumulada:.6f}")
    denominador *= 2

print("RESULTADO FINAL:")
print(f"Número de términos necesarios: {n_terminos}")
print(f"Valor de la suma alcanzada:    {suma_acumulada:.8f}")