datos = {
    "Niños":   {"suma_peso": 0, "cantidad": 0},
    "Jóvenes": {"suma_peso": 0, "cantidad": 0},
    "Adultos": {"suma_peso": 0, "cantidad": 0},
    "Viejos":  {"suma_peso": 0, "cantidad": 0}
}

print("SISTEMA DE MUESTREO DE PESO")


for i in range(1, 5):
    print(f"\nPersona {i}:")
    edad = int(input("Ingrese la edad: "))
    peso = float(input("Ingrese el peso (kg): "))

    if 0 <= edad <= 12:
        categoria = "Niños"
    elif 13 <= edad <= 29:
        categoria = "Jóvenes"
    elif 30 <= edad <= 59:
        categoria = "Adultos"
    else:
        categoria = "Viejos"

    datos[categoria]["suma_peso"] += peso
    datos[categoria]["cantidad"] += 1


print("RESULTADOS DE LOS PROMEDIOS")

for cat, valores in datos.items():
    if valores["cantidad"] > 0:
        promedio = valores["suma_peso"] / valores["cantidad"]
        print(f"{cat}: {promedio:.2f} kg (Basado en {valores['cantidad']} personas)")
    else:
        print(f"{cat}: No se registraron datos.")