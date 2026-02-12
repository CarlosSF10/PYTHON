costo_inicial = float(input("Ingrese el costo del automóvil/terreno: "))
tasa_deval_auto = float(input("Ingrese el % de devaluación anual del auto (ej. 10): "))
tasa_increm_terr = float(input("Ingrese el % de incremento anual del terreno (ej. 15): "))


valor_final_auto = costo_inicial * (1 - tasa_deval_auto / 100) ** 3
valor_final_terr = costo_inicial * (1 + tasa_increm_terr / 100) ** 3

total_devaluacion_auto = costo_inicial - valor_final_auto
total_incremento_terr = valor_final_terr - costo_inicial

print("\n--- Resultados tras 3 años ---")
print(f"Devaluación total del auto: {total_devaluacion_auto:.2f}")
print(f"Mitad del incremento del terreno: {total_incremento_terr / 2:.2f}")

if total_devaluacion_auto <= (total_incremento_terr / 2):
    print(" DECISIÓN: COMPRAR EL AUTOMÓVIL")
else:
    print(" DECISIÓN: COMPRAR EL TERRENO")