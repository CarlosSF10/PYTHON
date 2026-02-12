def suma_divisores(n):
    suma = 0
    for i in range(1, n):
        if n % i == 0:
            suma += i
    return suma

print("VERIFICADOR DE NÚMEROS AMIGOS")
print("-" * 30)

num_a = int(input("Ingrese el primer número (A): "))
num_b = int(input("Ingrese el segundo número (B): "))

suma_a = suma_divisores(num_a)
suma_b = suma_divisores(num_b)

print(f"\nSuma de divisores de {num_a}: {suma_a}")
print(f"Suma de divisores de {num_b}: {suma_b}")

if suma_a == num_b and suma_b == num_a:
    print(f"\n¡Correcto! {num_a} y {num_b} son números amigos.")
else:
    print(f"\nLos números {num_a} y {num_b} NO son amigos.")