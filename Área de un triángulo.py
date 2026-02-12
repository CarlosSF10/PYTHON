import math
a = float(input("Lado a: "))
b = float(input("Lado b: "))
c = float(input("Lado c: "))

p = (a + b + c) / 2
area = math.sqrt(p * (p - a) * (p - b) * (p - c))

print(f"El área del triángulo es: {area:.2f}")