edad_meses = int(input("Edad en meses (si es mayor a un año, convierta a meses): "))
hemoglobina = float(input("Nivel de hemoglobina (g%): "))
sexo = input("Sexo (H/M): ").upper()

min_hgb = 0

if edad_meses <= 1:
    min_hgb = 13
elif 1 < edad_meses <= 6:
    min_hgb = 10
elif 6 < edad_meses <= 12:
    min_hgb = 11
elif 12 < edad_meses <= 60: 
    min_hgb = 11.5
elif 60 < edad_meses <= 120: 
    min_hgb = 12.6
elif 120 < edad_meses <= 180: 
    min_hgb = 13
elif edad_meses > 180: 
    if sexo == "M":
        min_hgb = 12
    else:
        min_hgb = 14

if hemoglobina < min_hgb:
    print("Resultado: POSITIVO para Anemia")
else:
    print("Resultado: NEGATIVO")