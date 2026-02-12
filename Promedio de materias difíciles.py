# Matemática
e_mat = float(input("Examen Matemática: "))
t_mat = (float(input("Tarea 1: ")) + float(input("Tarea 2: ")) + float(input("Tarea 3: "))) / 3
prom_mat = (e_mat * 0.9) + (t_mat * 0.1)

# Física
e_fis = float(input("Examen Física: "))
t_fis = (float(input("Tarea 1: ")) + float(input("Tarea 2: "))) / 2
prom_fis = (e_fis * 0.8) + (t_fis * 0.2)

# Química
e_qui = float(input("Examen Química: "))
t_qui = (float(input("Tarea 1: ")) + float(input("Tarea 2: ")) + float(input("Tarea 3: "))) / 3
prom_qui = (e_qui * 0.85) + (t_qui * 0.15)

prom_gral = (prom_mat + prom_fis + prom_qui) / 3

print(f"Matemática: {prom_mat:.2f} | Física: {prom_fis:.2f} | Química: {prom_qui:.2f}")
print(f"Promedio General: {prom_gral:.2f}")