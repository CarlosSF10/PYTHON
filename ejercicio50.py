suma_pares = 0

for n in range(97, 1004):
    if n % 2 == 0:
        suma_pares += n

print(f"La suma de los pares entre 97 y 1003 es: {suma_pares}")