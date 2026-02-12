area_lamina = 4 * 1.5
consumo_pieza = 0.5

cantidad = int(area_lamina // consumo_pieza)
desperdicio = area_lamina % consumo_pieza

print(f"Piezas fabricadas: {cantidad}")
print(f"Desperdicio: {desperdicio:.2f} m²")