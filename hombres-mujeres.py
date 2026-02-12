hombres = int(input("Ingrese la cantidad de hombres: "))
mujeres = int(input("Ingrese la cantidad de mujeres: "))
total = hombres + mujeres

p_hombres = (hombres / total) * 100
p_mujeres = (mujeres / total) * 100

print(f"Porcentaje de hombres: {p_hombres:.2f}%")
print(f"Porcentaje de mujeres: {p_mujeres:.2f}%")