numero = 1
perfectos_encontrados = 0

while perfectos_encontrados < 3:
    suma_divisores = 0
    for i in range(1, numero):
        if numero % i == 0:
            suma_divisores += i
    
    if suma_divisores == numero:
        print(f"Número perfecto encontrado: {numero}")
        perfectos_encontrados += 1
    
    numero += 1