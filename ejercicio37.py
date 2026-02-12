
a = int(input("Lado A: "))
b = int(input("Lado B: "))
c = int(input("Lado C: "))


if (a + b > c) and (a + c > b) and (b + c > a):
    

    if a == b == c:
        tipo = "Equilátero"
    elif a == b or b == c or a == c:
        tipo = "Isósceles"
    else:
        tipo = "Escaleno"
    
    s = (a + b + c) / 2
    
    area = (s * (s - a) * (s - b) * (s - c)) ** 0.5
    
    print("Es un triángulo", tipo)
    print("Su área es:", area)

else:
    print("No es un triángulo")