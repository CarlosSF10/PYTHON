# Chelines a Pesetas
chelines = float(input("Cantidad en chelines austriacos: "))
pesetas = (chelines / 100) * 956.871
print(f"Equivalente: {pesetas:.2f} pesetas")

# Dracmas a Francos Franceses
dracmas = float(input("Cantidad en dracmas griegos: "))
p_dracmas = (dracmas / 100) * 88.607
francos = p_dracmas / 20.110
print(f"Equivalente: {francos:.2f} francos franceses")

# Pesetas a Dólares y Liras
pesetas_in = float(input("Cantidad en pesetas: "))
dolares = pesetas_in / 122.499
liras = (pesetas_in / 9.289) * 100
print(f"Dólares: {dolares:.2f} | Liras: {liras:.2f}")