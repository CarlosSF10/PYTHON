G = 6.67259e-11
M_TIERRA = 5.97e24

total_satelites = 0
suma_fuerzas = 0
suma_masas = 0

mayor_fuerza = -1.0
menor_fuerza = float('inf')
mayor_masa = -1.0
mayor_altura = -1.0
menor_altura = float('inf')

while True:
    nombre = input()
    if nombre.lower() == 'fin':
        break
    
    pais = input()
    masa = float(input())
    distancia = float(input())
    
    fuerza = (G * masa * M_TIERRA) / (distancia ** 2)
    
    total_satelites += 1
    suma_fuerzas += fuerza
    suma_masas += masa
    
    if fuerza > mayor_fuerza:
        mayor_fuerza = fuerza
    if fuerza < menor_fuerza:
        menor_fuerza = fuerza
        
    if masa > mayor_masa:
        mayor_masa = masa
        
    if distancia > mayor_altura:
        mayor_altura = distancia
    if distancia < menor_altura:
        menor_altura = distancia

if total_satelites > 0:
    promedio_fuerza = suma_fuerzas / total_satelites
    promedio_masa = suma_masas / total_satelites
    
    print(f"a) Mayor fuerza: {mayor_fuerza:.4f} N")
    print(f"   Menor fuerza: {menor_fuerza:.4f} N")
    print(f"b) Fuerza promedio: {promedio_fuerza:.4f} N")
    print(f"c) Mayor masa: {mayor_masa:.2f} Kg")
    print(f"d) Masa promedio: {promedio_masa:.2f} Kg")
    print(f"e) Mayor altura: {mayor_altura:.2f} m")
    print(f"   Menor altura: {menor_altura:.2f} m")