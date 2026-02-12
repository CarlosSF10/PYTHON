total_ninos = 0
cont_tachira = 0
cont_dc = 0
g1 = 0
g2 = 0
g3 = 0
g4 = 0
ninos = 0
ninas = 0

while True:
    nombre_orf = input()
    if nombre_orf.lower() == 'fin':
        break
        
    estado = input().strip().lower()
    edad = int(input())
    sexo = input().strip().upper()
    
    total_ninos += 1
    
    if estado == "tachira":
        cont_tachira += 1
    elif estado == "distrito capital":
        cont_dc += 1
        
    if edad < 1:
        g1 += 1
    elif 1 <= edad <= 3:
        g2 += 1
    elif 4 <= edad <= 6:
        g3 += 1
    else:
        g4 += 1
        
    if sexo == 'M':
        ninos += 1
    elif sexo == 'F':
        ninas += 1

if total_ninos > 0:
    p_tachira = (cont_tachira / total_ninos) * 100
    p_dc = (cont_dc / total_ninos) * 100
    p_ninos = (ninos / total_ninos) * 100
    p_ninas = (ninas / total_ninos) * 100

    print(f"a. Táchira: {p_tachira:.2f}%, Distrito Capital: {p_dc:.2f}%")
    print(f"b. G1: {g1}, G2: {g2}, G3: {g3}, G4: {g4}")
    print(f"c. Niños: {ninos} ({p_ninos:.2f}%), Niñas: {ninas} ({p_ninas:.2f}%)")