metros = float(input("Ingrese la cantidad en metros: "))
pulgadas_totales = metros * 39.27
pies = int(pulgadas_totales // 12)
pulgadas_restantes = pulgadas_totales % 12

print(f"Equivale a: {pies} pies y {pulgadas_restantes:.2f} pulgadas")