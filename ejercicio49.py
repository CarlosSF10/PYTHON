total_personas = 100
tres_correctas = 0             # a
solo_1_y_2 = 0                 # b
solo_1_y_3 = 0                 # c
solo_2_y_3 = 0                 # d
al_menos_1 = 0                 # e
al_menos_2 = 0                 # f
al_menos_3 = 0                 # g
ninguna_correcta = 0           # h

print(f"Registro de respuestas para {total_personas} personas")

for i in range(1, total_personas + 1):
    print(f"\nPersona {i}:")
    p1 = input("¿Pregunta 1 correcta? (s/n): ").lower() == 's'
    p2 = input("¿Pregunta 2 correcta? (s/n): ").lower() == 's'
    p3 = input("¿Pregunta 3 correcta? (s/n): ").lower() == 's'

    if p1 and p2 and p3:
        tres_correctas += 1

    if p1 and p2 and not p3:
        solo_1_y_2 += 1
        
    if p1 and p3 and not p2:
        solo_1_y_3 += 1
        
    if p2 and p3 and not p1:
        solo_2_y_3 += 1
 
    if p1: al_menos_1 += 1
    if p2: al_menos_2 += 1
    if p3: al_menos_3 += 1
    
 
    if not p1 and not p2 and not p3:
        ninguna_correcta += 1

print("RESULTADOS DE LA PRUEBA")
print(f"a. Tres preguntas correctas: {tres_correctas}")
print(f"b. Solo 1ra y 2da correctas: {solo_1_y_2}")
print(f"c. Solo 1ra y 3ra correctas: {solo_1_y_3}")
print(f"d. Solo 2da y 3ra correctas: {solo_2_y_3}")
print(f"e. Al menos la 1ra correcta: {al_menos_1}")
print(f"f. Al menos la 2da correcta: {al_menos_2}")
print(f"g. Al menos la 3ra correcta: {al_menos_3}")
print(f"h. Ninguna correcta: {ninguna_correcta}")