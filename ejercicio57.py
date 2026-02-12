print("MÉTODO DE HERÓN PARA RAÍZ CUADRADA")

while True:
    n = float(input("Ingrese un número positivo (N): "))
    if n >= 0:
        break
    print("Error: El número debe ser positivo.")

x = 0.1  
diferencia = 1.0  
iteracion = 0

print(f"\nCalculando la raíz de {n}...")
print(f"{'Iteración':<12} | {'Valor RN':<15} | {'Diferencia':<15}")


while diferencia >= 0.000001:
    iteracion += 1

    rn = (x + n / x) / 2
    
    diferencia = abs(x - rn)
    
    print(f"{iteracion:<12} | {rn:<15.6f} | {diferencia:<15.8f}")
    x = rn

print(f"La raíz cuadrada aproximada de {n} es: {rn:.6f}")