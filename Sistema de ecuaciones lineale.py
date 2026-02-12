a = float(input("a: ")); b = float(input("b: ")); c = float(input("c: "))
d = float(input("d: ")); e = float(input("e: ")); f = float(input("f: "))

denominador = (a * e - b * d)
if denominador != 0:
    x = (c * e - b * f) / denominador
    y = (a * f - c * d) / denominador
    print(f"X = {x:.4f}, Y = {y:.4f}")
else:
    print("El sistema no tiene solución única.")